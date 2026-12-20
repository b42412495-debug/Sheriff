import json
import math
import os
import time
import uuid
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

DEFAULT_DATA = {
    "config": {
        "restaurantName": "Sherif’s Biryani",
        # Harohalli, Kanakapura Main Rd, Karnataka 562112 (editable in Manager Settings)
        "lat": 12.6815,
        "lng": 77.4690,
        "radiusMeters": 150,
        "geofenceEnabled": False,
        "mapsUrl": "https://maps.app.goo.gl/N5HTbVsyDXgn3hRh6",
        "tableCount": 10,
    },
    "menu": [
        # BIRYANI'S
        {"id": "biryani-rice", "category": "Biryani's", "name": "Biryani Rice", "desc": "Fragrant saffron basmati dum rice", "price": 80, "tag": "Biryani's"},
        {"id": "chicken-biryani", "category": "Biryani's", "name": "Chicken Biryani", "desc": "Authentic slow-cooked dum chicken biryani", "price": 129, "tag": "Bestseller"},
        {"id": "mutton-biryani", "category": "Biryani's", "name": "Mutton Biryani", "desc": "Tender mutton layered with saffron rice", "price": 280, "tag": "Chef's Pick"},
        {"id": "chicken-family-pack", "category": "Biryani's", "name": "Chicken Biryani Family Pack", "desc": "Serves 4 + Unlimited Rice", "price": 530, "tag": "Family Pack"},
        {"id": "mutton-family-pack", "category": "Biryani's", "name": "Mutton Biryani Family Pack", "desc": "Serves 4 + Unlimited Rice", "price": 1150, "tag": "Family Pack"},
        # INDIAN BREAD'S
        {"id": "rumali-roti", "category": "Indian Breads", "name": "Rumali Roti", "desc": "Soft thin hand-tossed rumali roti", "price": 20, "tag": "Indian Breads"},
        {"id": "kerala-paratha", "category": "Indian Breads", "name": "Kerala Paratha", "desc": "Flaky layered Malabar paratha", "price": 30, "tag": "Indian Breads"},
        # GRAVIES
        {"id": "butter-chicken", "category": "Gravies", "name": "Butter Chicken", "desc": "Rich creamy tomato butter gravy", "price": 180, "tag": "Gravies"},
        {"id": "hyderabadi-chicken", "category": "Gravies", "name": "Hyderabadi Chicken", "desc": "Spicy Hyderabadi style chicken gravy", "price": 180, "tag": "Gravies"},
        # SHAWARMA
        {"id": "classic-shawarma", "category": "Shawarma", "name": "Classic Shawarma", "desc": "Juicy grilled chicken roll with garlic mayo", "price": 100, "tag": "Shawarma"},
        {"id": "special-shawarma", "category": "Shawarma", "name": "Special Shawarma (Peri Peri / Tandoori)", "desc": "Peri Peri or Tandoori spiced shawarma", "price": 120, "tag": "Shawarma"},
        # COFFEE & TEA
        {"id": "espresso", "category": "Coffee & Tea", "name": "Espresso", "desc": "Strong single-shot espresso", "price": 70, "tag": "Coffee"},
        {"id": "cappuccino", "category": "Coffee & Tea", "name": "Cappuccino", "desc": "Rich espresso with steamed milk foam", "price": 109, "tag": "Coffee"},
        {"id": "filter-coffee", "category": "Coffee & Tea", "name": "Filter Coffee", "desc": "Traditional South Indian filter coffee", "price": 30, "tag": "Coffee"},
        {"id": "hot-chocolate", "category": "Coffee & Tea", "name": "Hot Chocolate", "desc": "Warm velvety cocoa", "price": 80, "tag": "Coffee"},
        {"id": "cold-coffee-classic", "category": "Coffee & Tea", "name": "Cold Coffee Classic", "desc": "Chilled blended iced coffee", "price": 90, "tag": "Coffee"},
        {"id": "masala-chai", "category": "Coffee & Tea", "name": "Masala Chai", "desc": "Spiced Indian milk tea", "price": 20, "tag": "Tea"},
        {"id": "green-lemon-tea", "category": "Coffee & Tea", "name": "Green Tea / Lemon Tea", "desc": "Refreshing brewed green or lemon tea", "price": 30, "tag": "Tea"},
        {"id": "hot-mocha", "category": "Coffee & Tea", "name": "Hot Mocha", "desc": "Chocolate-infused hot coffee", "price": 30, "tag": "Tea"},
        # COLD COFFEE & SHAKES
        {"id": "cold-coffee-shake", "category": "Shakes", "name": "Cold Coffee Shake", "desc": "Creamy cold coffee shake", "price": 60, "tag": "Shakes"},
        {"id": "chocolate-shake", "category": "Shakes", "name": "Chocolate Shake", "desc": "Thick chocolate milkshake", "price": 70, "tag": "Shakes"},
        {"id": "oreo-shake", "category": "Shakes", "name": "Oreo Shake", "desc": "Crushed Oreo cookies & cream shake", "price": 70, "tag": "Shakes"},
        {"id": "peanut-butter-shake", "category": "Shakes", "name": "Peanut Butter Shake", "desc": "Rich creamy peanut butter shake", "price": 70, "tag": "Shakes"},
        {"id": "butterscotch-shake", "category": "Shakes", "name": "Butterscotch Shake", "desc": "Sweet caramelized butterscotch shake", "price": 70, "tag": "Shakes"},
        {"id": "strawberry-shake", "category": "Shakes", "name": "Strawberry Shake", "desc": "Fresh strawberry milkshake", "price": 60, "tag": "Shakes"},
        {"id": "banana-shake", "category": "Shakes", "name": "Banana Shake", "desc": "Fresh blended banana shake", "price": 65, "tag": "Shakes"},
        {"id": "kitkat-shake", "category": "Shakes", "name": "Kit Kat Shake", "desc": "Crunchy Kit Kat chocolate shake", "price": 70, "tag": "Shakes"},
        # MOCKTAILS & FRESH JUICES
        {"id": "virgin-mojito", "category": "Mocktails & Juices", "name": "Virgin Mojito", "desc": "Mint, lime & sparkling fizz", "price": 89, "tag": "Mocktails"},
        {"id": "blue-lagoon", "category": "Mocktails & Juices", "name": "Blue Lagoon", "desc": "Chilled citrus blue curacao cooler", "price": 89, "tag": "Mocktails"},
        {"id": "strawberry-cooler", "category": "Mocktails & Juices", "name": "Strawberry Cooler", "desc": "Refreshing strawberry fizz", "price": 89, "tag": "Mocktails"},
        {"id": "green-apple-fizz", "category": "Mocktails & Juices", "name": "Green Apple Fizz", "desc": "Crisp green apple sparkler", "price": 89, "tag": "Mocktails"},
        {"id": "mint-cooler", "category": "Mocktails & Juices", "name": "Mint Cooler", "desc": "Garden mint & lemon refresher", "price": 89, "tag": "Mocktails"},
        {"id": "watermelon-cooler", "category": "Mocktails & Juices", "name": "Watermelon Cooler", "desc": "Chilled watermelon refresher", "price": 89, "tag": "Mocktails"},
        {"id": "cranberry", "category": "Mocktails & Juices", "name": "Cranberry", "desc": "Chilled cranberry cooler", "price": 89, "tag": "Mocktails"},
        {"id": "lemon-soda", "category": "Mocktails & Juices", "name": "Lemon Soda", "desc": "Fresh lime sparkling soda", "price": 50, "tag": "Juices"},
        {"id": "mousambi", "category": "Mocktails & Juices", "name": "Mousambi Juice", "desc": "Fresh sweet lime juice", "price": 50, "tag": "Juices"},
        # SANDWICHES & WRAPS
        {"id": "classic-veg-sandwich", "category": "Sandwiches & Wraps", "name": "Classic Veg Sandwich", "desc": "Fresh veggies & herb spread", "price": 70, "tag": "Sandwiches"},
        {"id": "bombay-grilled-sandwich", "category": "Sandwiches & Wraps", "name": "Bombay Grilled Sandwich", "desc": "Crispy spiced Bombay-style toastie", "price": 80, "tag": "Sandwiches"},
        {"id": "paneer-tikka-sandwich", "category": "Sandwiches & Wraps", "name": "Paneer Tikka Sandwich", "desc": "Grilled smoky paneer tikka filling", "price": 90, "tag": "Sandwiches"},
        {"id": "club-sandwich", "category": "Sandwiches & Wraps", "name": "Club Sandwich", "desc": "Triple-layered toasted club sandwich", "price": 90, "tag": "Sandwiches"},
        {"id": "corn-cheese-sandwich", "category": "Sandwiches & Wraps", "name": "Corn and Cheese Sandwich", "desc": "Sweet corn & melted cheese", "price": 70, "tag": "Sandwiches"},
        {"id": "chicken-tikka-roll", "category": "Sandwiches & Wraps", "name": "Chicken Tikka Roll", "desc": "Spiced chicken tikka wrapped warm", "price": 80, "tag": "Wraps"},
        {"id": "chicken-wrap", "category": "Sandwiches & Wraps", "name": "Chicken Wrap", "desc": "Grilled chicken & crisp veggies wrap", "price": 80, "tag": "Wraps"},
        {"id": "egg-mayo-sandwich", "category": "Sandwiches & Wraps", "name": "Egg Mayo Sandwich", "desc": "Creamy egg salad sandwich", "price": 60, "tag": "Sandwiches"},
        # SNACKS
        {"id": "peri-peri-fries", "category": "Snacks", "name": "Peri Peri Fries", "desc": "Crispy fries tossed in peri peri spice", "price": 69, "tag": "Snacks"},
        {"id": "fries", "category": "Snacks", "name": "Fries", "desc": "Classic golden salted french fries", "price": 59, "tag": "Snacks"},
        {"id": "loaded-fries", "category": "Snacks", "name": "Loaded Fries", "desc": "Cheese & sauce loaded fries", "price": 90, "tag": "Snacks"},
        {"id": "loaded-nachos", "category": "Snacks", "name": "Loaded Nachos", "desc": "Crispy nachos with cheese & salsa", "price": 90, "tag": "Snacks"},
        {"id": "chicken-popcorn", "category": "Snacks", "name": "Chicken Popcorn", "desc": "Bite-sized crispy chicken popcorn", "price": 110, "tag": "Snacks"},
        {"id": "loaded-chicken-popcorn", "category": "Snacks", "name": "Loaded Chicken Popcorn", "desc": "Saucy cheese-loaded chicken popcorn", "price": 130, "tag": "Snacks"},
        {"id": "veg-spring-roll", "category": "Snacks", "name": "Veg Spring Roll", "desc": "Crispy golden vegetable spring rolls", "price": 60, "tag": "Snacks"},
        {"id": "nuggets", "category": "Snacks", "name": "Nuggets", "desc": "Crispy golden nuggets", "price": 60, "tag": "Snacks"},
        # PIZZA & BURGERS
        {"id": "margherita-pizza", "category": "Pizza & Burgers", "name": "Margherita Pizza", "desc": "Classic mozzarella & tomato basil", "price": 110, "tag": "Pizza"},
        {"id": "farmhouse-pizza", "category": "Pizza & Burgers", "name": "Farmhouse Pizza", "desc": "Loaded fresh farm veggies & cheese", "price": 139, "tag": "Pizza"},
        {"id": "chicken-tikka-pizza", "category": "Pizza & Burgers", "name": "Chicken Tikka Pizza", "desc": "Smoky chicken tikka & mozzarella", "price": 179, "tag": "Pizza"},
        {"id": "veggie-deluxe-pizza", "category": "Pizza & Burgers", "name": "Veggie Deluxe Pizza", "desc": "Assorted bell peppers, olives & corn", "price": 139, "tag": "Pizza"},
        {"id": "classic-burger", "category": "Pizza & Burgers", "name": "Classic Burger", "desc": "Crispy patty, lettuce & house sauce", "price": 109, "tag": "Burger"},
        {"id": "cheese-burger", "category": "Pizza & Burgers", "name": "Cheese Burger", "desc": "Melted cheddar burger", "price": 119, "tag": "Burger"},
        {"id": "zinger-burger", "category": "Pizza & Burgers", "name": "Zinger Burger", "desc": "Crunchy spiced zinger fillet burger", "price": 139, "tag": "Burger"},
        # DESSERTS
        {"id": "brownie-ice-cream", "category": "Desserts", "name": "Brownie with Ice Cream", "desc": "Warm chocolate brownie with vanilla scoop", "price": 109, "tag": "Desserts"},
        {"id": "chocolate-lava-cake", "category": "Desserts", "name": "Chocolate Lava Cake", "desc": "Warm molten chocolate center cake", "price": 129, "tag": "Desserts"},
        {"id": "vanilla-ice-cream", "category": "Desserts", "name": "Vanilla Ice Cream", "desc": "Creamy classic vanilla scoop", "price": 70, "tag": "Desserts"},
        {"id": "chocolate-ice-cream", "category": "Desserts", "name": "Chocolate Ice Cream", "desc": "Rich Belgian chocolate scoop", "price": 70, "tag": "Desserts"},
        {"id": "strawberry-delight", "category": "Desserts", "name": "Strawberry Delight", "desc": "Sweet strawberry dessert cup", "price": 110, "tag": "Desserts"},
        # PASTA
        {"id": "white-sauce-pasta", "category": "Pasta", "name": "White Sauce Pasta", "desc": "Creamy garlic parmesan penne", "price": 109, "tag": "Pasta"},
        {"id": "red-sauce-pasta", "category": "Pasta", "name": "Red Sauce Pasta", "desc": "Tangy herb tomato basil pasta", "price": 109, "tag": "Pasta"},
        {"id": "alfredo-pasta", "category": "Pasta", "name": "Alfredo Pasta", "desc": "Rich buttery Alfredo cream pasta", "price": 159, "tag": "Pasta"},
        {"id": "pesto-pasta", "category": "Pasta", "name": "Pesto Pasta", "desc": "Fresh basil pesto & pine-nut style pasta", "price": 129, "tag": "Pasta"},
        {"id": "spicy-arrabbiata-pasta", "category": "Pasta", "name": "Spicy Arrabbiata Pasta", "desc": "Fiery chili-garlic tomato pasta", "price": 159, "tag": "Pasta"},
    ],
    "orders": [],
    "earnings": [],
}

DONE_TTL_MS = 10 * 60 * 1000  # 10 minutes


def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return json.loads(json.dumps(DEFAULT_DATA))
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "earnings" not in data:
        data["earnings"] = list(data.get("orders", []))
    return data


def purge_expired_done_orders(data):
    now = int(time.time() * 1000)
    before = len(data["orders"])
    kept = []
    for o in data["orders"]:
        if o.get("status") == "done":
            done_at = o.get("doneAt") or o.get("updatedAt") or now
            if now - done_at >= DONE_TTL_MS:
                continue
        kept.append(o)
    if len(kept) != before:
        data["orders"] = kept
        save_data(data)


def sync_to_earnings(data, order):
    ledger = data.setdefault("earnings", [])
    for idx, existing in enumerate(ledger):
        if existing["id"] == order["id"]:
            ledger[idx] = json.loads(json.dumps(order))
            return
    ledger.append(json.loads(json.dumps(order)))


def today_date_str(ts_ms):
    return time.strftime("%Y-%m-%d", time.localtime(ts_ms / 1000.0))


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def haversine_meters(lat1, lng1, lat2, lng2):
    r = 6371000.0
    p1 = math.radians(lat1)
    p2 = math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = (
        math.sin(dp / 2) ** 2
        + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    )
    return 2 * r * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def get_occupied_tables(data):
    # A table stays occupied/blocked from 'placed' through 'completed' until manager marks it 'done'
    occupied = {}
    for o in data["orders"]:
        if o.get("status") in ("placed", "cooking", "completed"):
            occupied[str(o["table"])] = o["id"]
    return occupied


class BiryaniHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def send_json(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/menu":
            data = load_data()
            return self.send_json(
                200,
                {
                    "menu": data["menu"],
                    "config": data["config"],
                    "occupiedTables": list(get_occupied_tables(data).keys()),
                },
            )

        if path == "/api/config":
            data = load_data()
            return self.send_json(200, data["config"])

        if path == "/api/orders":
            data = load_data()
            purge_expired_done_orders(data)
            orders = sorted(
                data["orders"], key=lambda o: o.get("createdAt", 0), reverse=True
            )
            return self.send_json(200, {"orders": orders})

        if path == "/api/earnings":
            data = load_data()
            today_str = time.strftime("%Y-%m-%d", time.localtime())
            # Merge any orders not yet in earnings ledger
            for o in data.get("orders", []):
                sync_to_earnings(data, o)
            today_orders = [
                o
                for o in data.get("earnings", [])
                if today_date_str(o.get("createdAt", 0)) == today_str
            ]
            today_orders.sort(key=lambda o: o.get("createdAt", 0), reverse=True)
            total_amount = sum(o.get("total", 0) for o in today_orders)
            return self.send_json(
                200,
                {
                    "date": today_str,
                    "totalAmount": total_amount,
                    "orderCount": len(today_orders),
                    "orders": today_orders,
                },
            )

        if path.startswith("/api/orders/"):
            order_id = path.split("/api/orders/", 1)[1].strip("/")
            data = load_data()
            for o in data["orders"]:
                if o["id"] == order_id:
                    return self.send_json(200, o)
            return self.send_json(404, {"error": "Order not found"})

        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/orders":
            try:
                body = self.read_json()
            except Exception:
                return self.send_json(400, {"error": "Invalid JSON"})

            data = load_data()
            cfg = data["config"]

            # Server-side geofence validation
            if cfg.get("geofenceEnabled", True):
                lat = body.get("lat")
                lng = body.get("lng")
                if lat is None or lng is None:
                    return self.send_json(
                        403,
                        {
                            "error": "OUTSIDE_RESTAURANT",
                            "message": "Visit Sheriffs biryani to order",
                        },
                    )
                dist = haversine_meters(
                    float(lat), float(lng), float(cfg["lat"]), float(cfg["lng"])
                )
                if dist > float(cfg.get("radiusMeters", 150)):
                    return self.send_json(
                        403,
                        {
                            "error": "OUTSIDE_RESTAURANT",
                            "message": "Visit Sheriffs biryani to order",
                            "distanceMeters": round(dist),
                        },
                    )

            items = body.get("items", [])
            if not items:
                return self.send_json(400, {"error": "Cart is empty"})

            menu_map = {m["id"]: m for m in data["menu"]}
            verified_items = []
            total = 0
            for it in items:
                m = menu_map.get(it.get("id"))
                qty = int(it.get("qty", 0))
                if m and qty > 0:
                    sub = m["price"] * qty
                    total += sub
                    verified_items.append(
                        {
                            "id": m["id"],
                            "name": m["name"],
                            "price": m["price"],
                            "qty": qty,
                            "subtotal": sub,
                        }
                    )

            if not verified_items:
                return self.send_json(400, {"error": "No valid menu items"})

            table_str = str(body.get("table", "1"))
            if table_str in get_occupied_tables(data):
                return self.send_json(
                    409,
                    {
                        "error": "TABLE_OCCUPIED",
                        "message": f"Table {table_str} is currently occupied. Please choose another table or wait for the manager to free it.",
                    },
                )

            now = int(time.time() * 1000)
            order = {
                "id": f"SB-{str(uuid.uuid4())[:6].upper()}",
                "table": table_str,
                "customerName": str(body.get("customerName", "")).strip() or "Guest",
                "items": verified_items,
                "total": total,
                "status": "placed",  # placed -> cooking -> completed -> done
                "rating": None,
                "createdAt": now,
                "updatedAt": now,
            }
            data["orders"].append(order)
            sync_to_earnings(data, order)
            save_data(data)
            return self.send_json(201, order)

        if path == "/api/config":
            try:
                body = self.read_json()
            except Exception:
                return self.send_json(400, {"error": "Invalid JSON"})
            data = load_data()
            cfg = data["config"]
            for key in ("lat", "lng", "radiusMeters", "geofenceEnabled", "mapsUrl", "tableCount"):
                if key in body:
                    cfg[key] = body[key]
            save_data(data)
            return self.send_json(200, cfg)

        return self.send_json(404, {"error": "Not found"})

    def do_PATCH(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path.startswith("/api/orders/"):
            order_id = path.split("/api/orders/", 1)[1].strip("/")
            try:
                body = self.read_json()
            except Exception:
                return self.send_json(400, {"error": "Invalid JSON"})

            data = load_data()
            for o in data["orders"]:
                if o["id"] == order_id:
                    if "status" in body and body["status"] in (
                        "placed",
                        "cooking",
                        "completed",
                        "done",
                    ):
                        o["status"] = body["status"]
                        if body["status"] == "done" and not o.get("doneAt"):
                            o["doneAt"] = int(time.time() * 1000)
                    if "rating" in body:
                        o["rating"] = body["rating"]
                    o["updatedAt"] = int(time.time() * 1000)
                    sync_to_earnings(data, o)
                    save_data(data)
                    return self.send_json(200, o)
            return self.send_json(404, {"error": "Order not found"})

        return self.send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    load_data()
    port = int(os.environ.get("PORT", 8770))
    server = ThreadingHTTPServer(("0.0.0.0", port), BiryaniHandler)
    print(f"Sherif's Biryani QR Server running on http://localhost:{port}")
    server.serve_forever()
