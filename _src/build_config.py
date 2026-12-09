S3 = "https://s3.amazonaws.com/webflow-prod-assets/65019d243848d613fb59e79a/"
CDN = "https://cdn.prod.website-files.com/65019d243848d613fb59e7df/"
# Client logo wall: (name, image URL). Any colour works, the site shows them in white.
CLIENTS = [
 ("Mobicom", "https://webstatic.mobicom.mn/content/mcommerce/uploads/white_text.svg"),
 ("Unitel", "https://www.unitel.mn/img/logo.svg"),
 ("Pizza Hut", "https://logotyp.us/file/pizza-hut.svg"),
 ("Vidan", S3 + "650295ef69553d37d6b57d3e_Logo-1.png"),
 ("APU Dairy", S3 + "650295ef8d94b5a79153f91a_Logo-3.png"),
 ("Wettrust", S3 + "650295ef96ae11e0664d0bf4_Logo-2.png"),
 ("LaMuse", S3 + "650295ef3ed0ae8b6d46ffe9_Logo-4.png"),
 ("Mongolian Marketing Association", S3 + "65029666202da9cf0aad4afd_Logo-5.png"),
 ("Dorvon Olzii", S3 + "6502bb97d9992658b408cd71_Logo-12.png"),
 ("Black Energy", S3 + "6502b8ef3ed0ae8b6d6ca2ee_Logo-7.png"),
 ("Moncon Construction", S3 + "6502b8ef9f32800ab71d7a1b_Logo-6.png"),
 ("Owolovo", S3 + "6502b8ef5a2a96c905d7c993_Logo-8.png"),
 ("Cable House", S3 + "6502b953e911682b427d476f_Logo-9.png"),
 ("Jur Ur", S3 + "6502b9aead0e7c8b64ee236a_Logo-10.png"),
 ("Jack's Coffee", S3 + "6502ba17eb0ca70960e72175_Logo-11.png"),
]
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
