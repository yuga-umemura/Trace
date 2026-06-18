import uuid
from app.core.database import SessionLocal
from app.infrastructure.db.models.store import StoreModel

stores = [
    {
        "slug": "urban-research",
        "name": "URBAN RESEARCH",
        "area": "渋谷 / 表参道",
        "address": None,
        "map_url": None,
        "price_min": 8000,
        "price_max": 25000,
        "styles": ["きれいめ", "カジュアル", "シンプル"],
        "colors": ["#1a1714", "#3d3833", "#8a847c", "#d8d2c4"],
        "tagline": "きれいめカジュアルの定番。ジャケット1枚で印象を変えられる、大人の基本形。",
        "description": (
            "都市生活者のためのセレクトショップとして長く支持されているブランド。"
            "シンプルなのにきちんと見える、絶妙なバランスのアイテムが揃う。"
            "ジャケット、ニット、テーパードパンツといった「合わせるだけで様になる」基本形が強み。"
            "20代後半から30代の男性が、最初の「きれいめ一着」を探すなら最有力。"
        ),
    },
    {
        "slug": "journal-standard",
        "name": "JOURNAL STANDARD",
        "area": "渋谷 / 新宿",
        "address": None,
        "map_url": None,
        "price_min": 10000,
        "price_max": 30000,
        "styles": ["アメカジ", "きれいめ", "ミリタリー"],
        "colors": ["#5a5d3e", "#b89968", "#3d3833", "#ebe6db"],
        "tagline": "アメカジとモードの中間。ミリタリーの匂いを残しつつ、きれいめに着られる。",
        "description": (
            "90年代から続くセレクトショップの中でも、最も「物語のある服」を選びやすいブランド。"
            "M-65、デッキジャケット、フライトジャケットといった軍モノを、現代的に再解釈して提案する。"
            "きれいめ過ぎず、カジュアル過ぎず、年齢が上がっても着られるバランス感が魅力。"
        ),
    },
    {
        "slug": "beauty-and-youth",
        "name": "BEAUTY&YOUTH",
        "area": "表参道 / 新宿",
        "address": None,
        "map_url": None,
        "price_min": 15000,
        "price_max": 45000,
        "styles": ["モード", "きれいめ", "シンプル"],
        "colors": ["#1a1714", "#0a0a0a", "#8a847c", "#f4f1ea"],
        "tagline": "モノトーン、ミニマル、上質。「服にお金をかけ始めた」最初の一歩。",
        "description": (
            "UNITED ARROWSのレーベルの中でも、最も都会的でモードに寄ったポジション。"
            "黒・グレー・ベージュを基調に、シルエットで魅せるシンプルな美しさ。"
            "「足し算より引き算」を学べる店として、ファッションを真剣に考え始めた人に支持される。"
        ),
    },
    {
        "slug": "freaks-store",
        "name": "FREAK'S STORE",
        "area": "渋谷 / 原宿",
        "address": None,
        "map_url": None,
        "price_min": 5000,
        "price_max": 18000,
        "styles": ["アメカジ", "カジュアル", "ストリート"],
        "colors": ["#5a5d3e", "#b89968", "#962f12", "#1a1714"],
        "tagline": "アウトドアとアメカジの折衷。ラフに着られて、こなれて見える。",
        "description": (
            "もともとアメリカ古着のセレクトから始まったブランド。"
            "現在はオリジナルを中心に、ワーク、アウトドア、ミリタリーの要素をミックスしたカジュアルを提案する。"
            "手の出しやすい価格帯で、「普段着の質を一段上げたい」というニーズに応える。"
        ),
    },
    {
        "slug": "uniqlo",
        "name": "UNIQLO",
        "area": "全国 / 渋谷・新宿",
        "address": None,
        "map_url": None,
        "price_min": 1990,
        "price_max": 9990,
        "styles": ["シンプル", "ベーシック"],
        "colors": ["#1a1714", "#8a847c", "#ebe6db", "#3d3833"],
        "tagline": "迷ったときの基本形。ベーシックを買い直すには、いまだに最強。",
        "description": (
            "ベーシックの基準を作り続ける、日本最大のSPA。"
            "コラボラインのUやCを含めると、シンプルから少しモード寄りまで幅広くカバーする。"
            "「土台」を整える場所として、どのタイプの人にも一定の価値を返す。"
        ),
    },
]


def seed() -> None:
    db = SessionLocal()
    try:
        for store in stores:
            existing_store = (
                db.query(StoreModel).filter(StoreModel.slug == store["slug"]).first()
            )

            if existing_store:
                for key, value in store.items():
                    setattr(existing_store, key, value)

            else:
                db.add(StoreModel(id=uuid.uuid4(), **store))
        db.commit()
        print(f"Seeded {len(stores)} stores.")

    finally:
        db.close()


if __name__ == "__main__":
    seed()
