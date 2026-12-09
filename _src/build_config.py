S3 = "https://s3.amazonaws.com/webflow-prod-assets/65019d243848d613fb59e79a/"
CDN = "https://cdn.prod.website-files.com/65019d243848d613fb59e7df/"
# Client logo wall: (name, image URL or local path, width/height ratio).
# Any colour works, the site shows them in white. Local files live in img/logos/.
CLIENTS = [
 ("Mobicom", "https://webstatic.mobicom.mn/content/mcommerce/uploads/white_text.svg", 1.92),
 ("Unitel", "https://www.unitel.mn/img/logo.svg", 5.03),
 ("Pizza Hut", "https://logotyp.us/file/pizza-hut.svg", 1.25),
 ("Ulaanbaatar Coffee", "img/logos/ulaanbaatar-coffee.png", 2.03),
 ("APU Dairy", "img/logos/apu-dairy.png", 3.35),
 ("Milkman", "img/logos/milkman.png", 1.65),
 ("Vidan", "img/logos/vidan.png", 4.95),
 ("Pinuta", "img/logos/pinuta.png", 4.23),
 ("Dorvon Olzii", "img/logos/dorvon-olzii.png", 6.52),
 ("Mongolian Marketing Association", "img/logos/mmh.png", 4.22),
 ("Shargaljuut", "img/logos/shargaljuut.png", 1.70),
 ("Owolovo", "img/logos/owolovo.png", 4.90),
 ("Black Energy", "img/logos/black-energy.png", 2.61, "tones"),
]
# add "tones" as a 4th value to keep a logo's grey shades instead of flat white
# Tight viewBox for SVG logos that ship with empty space around them
LOGO_VIEWBOX = {
 "https://webstatic.mobicom.mn/content/mcommerce/uploads/white_text.svg": "83.8 37.6 461.7 240.9",
 "https://logotyp.us/file/pizza-hut.svg": "145 92 270 216",
}
SERVICES = [
 ("Branding", CDN+"6525157cb540019b8fa2c722_017-pencil.svg", "Strategy-led identities: logo, visual system and brand guidelines that hold up on every surface, from a business card to a billboard."),
 ("Package design", CDN+"6525161d2fef3a860c1f1179_040-cardboard.svg", "Packaging that wins the shelf. Category research, structure, materials and print-ready artwork, all in one team."),
 ("Social media", CDN+"6525154a155a9dcfecf65f5b_051-mobile%20phone.svg", "Always-on content and community management that keeps your brand present and recognizable in the feed."),
 ("Video", CDN+"652514d7cde66887c8bcf3ee_070-video%20player.svg", "Concept, script, shoot and edit. Brand films, product stories and short-form video made for how people actually watch."),
 ("Marketing & campaigns", CDN+"652513b9fce92e0d3f6267a8_056-line%20chart.svg", "Integrated campaigns built on one sharp idea, planned across channels and measured against real business goals."),
 ("Product photography", CDN+"65251519fe3c96f540b5e2b8_057-photography.svg", "Studio and lifestyle product imagery, styled to your brand and ready for e-commerce, social and print."),
]
ANALYTICS_TOKEN = "0d010f5ebae64ed39301fbbd85f5a7f7"  # Cloudflare Web Analytics

# Share of each logo's box that is actually filled ("ink"), measured from the files.
# Used to give every logo the same visual weight. Re-measure when adding a logo.
LOGO_DENSITY = {
 "APU Dairy": 0.22, "Black Energy": 0.504, "Dorvon Olzii": 0.293, "Milkman": 0.601,
 "Mobicom": 0.33, "Mongolian Marketing Association": 0.184, "Owolovo": 0.206, "Pinuta": 0.45,
 "Pizza Hut": 0.435, "Shargaljuut": 0.176, "Ulaanbaatar Coffee": 0.218, "Unitel": 0.322, "Vidan": 0.621,
}
