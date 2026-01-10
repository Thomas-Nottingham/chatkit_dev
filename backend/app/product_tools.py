# from agents import function_tool, RunContextWrapper
# from chatkit.agents import AgentContext

# from .db import fetch_products_from_db
# from .product_widget import build_product_widget, product_widget_copy_text

# # Load product catalog once
# PRODUCTS = fetch_products_from_db()


# @function_tool(
#     description_override=(
#         "Show a product card for a specific product.\n"
#         "- `product_id`: ID or key of the product to display."
#     )
# )
# async def show_product_card(
#     ctx: RunContextWrapper[AgentContext],
#     product_id: str,
# ):
#     product = PRODUCTS.get(product_id)

#     if not product:
#         return {
#             "error": f"No product found with id '{product_id}'"
#         }

#     # Build widget
#     widget = build_product_widget(product)
#     print(widget.model_dump_json(indent=2))

#     # Stream widget to the client
#     await ctx.context.stream_widget(
#         widget,
#         copy_text=product_widget_copy_text(product),
#     )

#     # Optional: return minimal structured data for agent reasoning
#     return {
#         "id": product_id,
#         "title": product.get("title"),
#         "price": product.get("price"),
#         "currency": product.get("currency"),
#     }

from agents import function_tool, RunContextWrapper
from chatkit.agents import AgentContext

# IMPORTANT: Import the knowledge dictionary from your server file 

from .product_widget import build_product_widget, product_widget_copy_text
# Updated Product Knowledge with Web-Accessible Image Paths
# PRODUCT_KNOWLEDGE = {
#     "sku001": {
#         "labels": ["service", "support", "bot", "automation"],
#         "title": "Support Bot",
#         "description": (
#             "24/7 customer support automation as well as general information about your site. "
#             "Key features include: "
#             "Instant responses to common queries, "
#             "Reduction of support ticket volume by up to 60%, "
#             "Easy integration with existing systems, "
#             "Customizable knowledge base, "
#             "and Analytics and conversation insights."
#         ),
#         "price": "Pricing on request",
#         "currency": "GBP",
#         # changed to a relative web path
#         "image_url": "http://localhost:8000/static/support_bot.png", 
#         "product_url": "https://www.vitreon.co.uk/",
#     },
#     "sku002": {
#         "labels": ["service", "shopping", "assistant", "recommendations"],
#         "title": "Shopping Assistant",
#         "description": (
#             "Guides users to the right products and tackles customer support. "
#             "Includes everything in Support Bot, plus: "
#             "Personalized product recommendations, "
#             "Increase conversion rates by up to 35%, "
#             "Smart search and filtering assistance, "
#             "Cart abandonment recovery, "
#             "Order tracking and post-purchase support, "
#             "and Product comparison tools."
#         ),
#         "price": "Pricing on request",
#         "currency": "GBP",
#         "image_url": "http://localhost:8000/static/Shopping_bot.png",
#         "product_url": "https://www.vitreon.co.uk/",
#     },
#     "sku003": {
#         "labels": ["service", "custom", "integration", "enterprise"],
#         "title": "Custom AI Integration",
#         "description": (
#             "Tailored chatbot solutions customized to fit you and your needs. "
#             "Includes everything in Shopping Assistant, plus: "
#             "Bespoke AI training on your specific data, "
#             "Advanced integrations with your tools, "
#             "Custom workflows and automation, "
#             "Dedicated account manager, "
#             "Priority support and ongoing optimization, "
#             "and Multi-channel deployment (web, mobile, social)."
#         ),
#         "price": "Pricing on request",
#         "currency": "GBP",
#         "image_url": "http://localhost:8000/static/Custom_bot.png",
#         "product_url": "https://www.vitreon.co.uk/",
#     },
# }

# PRODUCT_KNOWLEDGE = {
#     "car001": {
#         "labels": ["compact", "economy", "city"],
#         "title": "Toyota Corolla",
#         "description": (
#             "A reliable and fuel‑efficient compact car ideal for city driving and everyday use. "
#             "Economical to run and easy to park, perfect for individuals or small families."
#         ),
#         "price": "From £29/day rental or £18,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/Toyota_Corolla_Hybrid_%28E210%29_IMG_4338.jpg/330px-Toyota_Corolla_Hybrid_%28E210%29_IMG_4338.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Toyota_Corolla"
#     },
#     "car002": {
#         "labels": ["sedan", "comfort", "family"],
#         "title": "Honda Accord",
#         "description": (
#             "A mid‑size sedan combining comfort, performance, and reliability. "
#             "Great for longer journeys or family travel with spacious seating and modern features."
#         ),
#         "price": "From £35/day rental or £22,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/26/2023_Honda_Accord_LX%2C_front_left%2C_07-13-2023.jpg/330px-2023_Honda_Accord_LX%2C_front_left%2C_07-13-2023.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Honda_Accord"
#     },
#     "car003": {
#         "labels": ["compact", "electric", "eco"],
#         "title": "Nissan Leaf",
#         "description": (
#             "A popular electric vehicle with zero emissions, perfect for environmentally conscious drivers. "
#             "Smooth ride and low operating costs make it ideal for both urban and suburban use."
#         ),
#         "price": "From £39/day rental or £25,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/73/Nissan_Leaf_%28ZE2%29_autoMOBIL_T%C3%BCbingen_2025_DSC_2752.jpg/330px-Nissan_Leaf_%28ZE2%29_autoMOBIL_T%C3%BCbingen_2025_DSC_2752.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Nissan_Leaf"
#     },
#     "car004": {
#         "labels": ["suv", "family", "adventure"],
#         "title": "Toyota RAV4",
#         "description": (
#             "A versatile SUV combining comfort and capability. "
#             "Excellent for family trips, weekend adventures, and all‑weather driving."
#         ),
#         "price": "From £45/day rental or £30,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0f/2019_Toyota_RAV4_LE_2.5L_front_4.14.19.jpg/330px-2019_Toyota_RAV4_LE_2.5L_front_4.14.19.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Toyota_RAV4"
#     },
#     "car005": {
#         "labels": ["luxury", "sedan", "comfort"],
#         "title": "BMW 5 Series",
#         "description": (
#             "A premium executive sedan offering refined performance, luxury interiors, and advanced technology. "
#             "Perfect for business travel or stylish personal use."
#         ),
#         "price": "From £75/day rental or £45,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/86/BMW_G60_520i_1X7A2443.jpg/330px-BMW_G60_520i_1X7A2443.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/BMW_5_Series"
#     },
#     "car006": {
#         "labels": ["sports", "performance", "coupe"],
#         "title": "Ford Mustang",
#         "description": (
#             "Iconic American muscle car with powerful performance and bold styling. "
#             "Ideal for drivers looking for excitement and presence on the road."
#         ),
#         "price": "From £85/day rental or £50,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d1/2018_Ford_Mustang_GT_5.0.jpg/330px-2018_Ford_Mustang_GT_5.0.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Ford_Mustang"
#     },
#     "car007": {
#         "labels": ["electric", "luxury", "performance"],
#         "title": "Tesla Model 3",
#         "description": (
#             "A leading electric sedan offering cutting‑edge technology, long range, and fast acceleration. "
#             "Ideal for drivers wanting efficiency without sacrificing performance."
#         ),
#         "price": "From £69/day rental or £40,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/2019_Tesla_Model_3_Performance_AWD_Front.jpg/330px-2019_Tesla_Model_3_Performance_AWD_Front.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Tesla_Model_3"
#     },
#     "car008": {
#         "labels": ["suv", "offroad", "adventure"],
#         "title": "Jeep Wrangler",
#         "description": (
#             "A rugged off‑road SUV built for adventure. "
#             "Great for outdoor trips, rough terrain, and scenic exploration."
#         ),
#         "price": "From £60/day rental or £35,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b9/2018_Jeep_Wrangler_Sahara_Unlimited_Multijet_2.1_Front.jpg/330px-2018_Jeep_Wrangler_Sahara_Unlimited_Multijet_2.1_Front.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Jeep_Wrangler"
#     },
#     "car009": {
#         "labels": ["compact", "city", "eco"],
#         "title": "Volkswagen Polo",
#         "description": (
#             "A compact and economical hatchback perfect for city driving and everyday commutes. "
#             "Easy to park and efficient on fuel."
#         ),
#         "price": "From £28/day rental or £16,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/79/VW_Polo_beats_%28VI%29_%E2%80%93_f_03032019.jpg/330px-VW_Polo_beats_%28VI%29_%E2%80%93_f_03032019.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Volkswagen_Polo"
#     },
#     "car010": {
#         "labels": ["van", "family", "cargo"],
#         "title": "Ford Transit Custom",
#         "description": (
#             "A spacious van suitable for large groups or cargo transport. "
#             "Great for family trips, moving goods, or group adventures."
#         ),
#         "price": "From £55/day rental or £32,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/89/2024_Ford_Transit_Custom_Limited_TDCi_-_1996cc_2.0_%28136PS%29_Diesel_-_Artisan_Red_-_08-2024%2C_Front.jpg/330px-2024_Ford_Transit_Custom_Limited_TDCi_-_1996cc_2.0_%28136PS%29_Diesel_-_Artisan_Red_-_08-2024%2C_Front.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Ford_Transit_Custom"
#     },
#     "car011": {
#         "labels": ["luxury", "suv", "comfort"],
#         "title": "Range Rover Vogue",
#         "description": (
#             "A premium luxury SUV combining supreme comfort and off‑road capability. "
#             "Ideal for high‑end travel and experiences."
#         ),
#         "price": "From £95/day rental or £70,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/17/2022_Land_Rover_Range_Rover_SE_P440e_AWD_Automatic_3.0_Front.jpg/330px-2022_Land_Rover_Range_Rover_SE_P440e_AWD_Automatic_3.0_Front.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Range_Rover"
#     },
#     "car012": {
#         "labels": ["electric", "suv"],
#         "title": "Audi e‑tron",
#         "description": (
#             "A sophisticated electric SUV with refined interiors, cutting‑edge tech, and strong performance. "
#             "Perfect for electric SUV buyers."
#         ),
#         "price": "From £80/day rental or £60,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d5/2020_Audi_e-Tron_Sport_50_Quattro.jpg/250px-2020_Audi_e-Tron_Sport_50_Quattro.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Audi_e-tron"
#     },
#     "car013": {
#         "labels": ["compact", "hatchback"],
#         "title": "Mini Cooper",
#         "description": (
#             "A stylish compact hatchback known for fun handling and iconic design. "
#             "Fantastic for city trips and short journeys."
#         ),
#         "price": "From £32/day rental or £20,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Mini_One_%28R50%29_%E2%80%93_Frontansicht%2C_12._Juni_2011%2C_D%C3%BCsseldorf.jpg/250px-Mini_One_%28R50%29_%E2%80%93_Frontansicht%2C_12._Juni_2011%2C_D%C3%BCsseldorf.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Mini_Cooper"
#     },
#     "car014": {
#         "labels": ["premium", "sedan"],
#         "title": "Mercedes‑Benz C‑Class",
#         "description": (
#             "A premium compact executive sedan with refined comfort and performance. "
#             "Ideal for business travel or elevated city driving."
#         ),
#         "price": "From £78/day rental or £48,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/be/Mercedes-Benz_W206_IMG_6380.jpg/330px-Mercedes-Benz_W206_IMG_6380.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Mercedes-Benz_C-Class"
#     },
#     "car015": {
#         "labels": ["electric", "compact"],
#         "title": "BMW i3",
#         "description": (
#             "A nimble electric city car with sustainable design and efficient range. "
#             "Perfect for urban driving with eco focus."
#         ),
#         "price": "From £42/day rental or £28,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/98/2018_BMW_i3_facelift_%281%29.jpg/330px-2018_BMW_i3_facelift_%281%29.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/BMW_i3"
#     },
#     "car016": {
#         "labels": ["sports", "performance"],
#         "title": "Porsche 911",
#         "description": (
#             "A legendary performance sports car with incredible handling and heritage. "
#             "Designed for driving enthusiasts seeking thrilling performance."
#         ),
#         "price": "From £150/day rental or £90,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a2/Porsche_911_No_1000000%2C_70_Years_Porsche_Sports_Car%2C_Berlin_%281X7A3888%29.jpg/330px-Porsche_911_No_1000000%2C_70_Years_Porsche_Sports_Car%2C_Berlin_%281X7A3888%29.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Porsche_911"
#     },
#     "car017": {
#         "labels": ["pickup", "utility"],
#         "title": "Ford F‑150",
#         "description": (
#             "A robust pickup truck with strong towing and cargo capacity. "
#             "Ideal for work, hauling, or outdoor activities."
#         ),
#         "price": "From £65/day rental or £38,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/39/Ford_F-150_Lariat_Luxury_2022.jpg/330px-Ford_F-150_Lariat_Luxury_2022.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Ford_F-150"
#     },
#     "car018": {
#         "labels": ["family", "estate"],
#         "title": "Volvo V60",
#         "description": (
#             "A spacious estate car with safety features and comfort. "
#             "Excellent choice for family travel and long excursions."
#         ),
#         "price": "From £50/day rental or £34,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1b/2018_Volvo_V60_Inscription_PRO_D4_Automatic_2.0.jpg/330px-2018_Volvo_V60_Inscription_PRO_D4_Automatic_2.0.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Volvo_V60"
#     },
#     "car019": {
#         "labels": ["hybrid", "suv"],
#         "title": "Toyota Prius + SUV",
#         "description": (
#             "A hybrid SUV offering improved fuel economy without sacrificing utility. "
#             "Great for eco‑friendly families."
#         ),
#         "price": "From £55/day rental or £36,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/94/2024_Toyota_Prius_Excel_PHEV_-_1987cc_2.0_%28225PS%29_Plug-in_Hybrid_-_Silver_Metallic_-_10-2024%2C_Front_Quarter.jpg/330px-2024_Toyota_Prius_Excel_PHEV_-_1987cc_2.0_%28225PS%29_Plug-in_Hybrid_-_Silver_Metallic_-_10-2024%2C_Front_Quarter.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Toyota_Prius"
#     },
#     "car020": {
#         "labels": ["luxury", "sport"],
#         "title": "Audi RS7",
#         "description": (
#             "A high‑performance luxury sport sedan with exhilarating power and refined features. "
#             "Perfect for drivers seeking both speed and comfort."
#         ),
#         "price": "From £140/day rental or £85,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cc/2019_Audi_A7_3.0_quattro_Premium_Plus_in_Brilliant_Black%2C_front_left.jpg/330px-2019_Audi_A7_3.0_quattro_Premium_Plus_in_Brilliant_Black%2C_front_left.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Audi_RS7"
#     },
#     "car021": {
#         "labels": ["compact", "eco"],
#         "title": "Hyundai i10",
#         "description": (
#             "A small and affordable city car that’s easy to drive and economical on fuel. "
#             "Ideal for everyday urban trips."
#         ),
#         "price": "From £25/day rental or £14,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0d/2023_Hyundai_i10_%28AC3%29_Autofr%C3%BChling_Ulm_IMG_9349.jpg/330px-2023_Hyundai_i10_%28AC3%29_Autofr%C3%BChling_Ulm_IMG_9349.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Hyundai_i10"
#     },
#     "car022": {
#         "labels": ["suv", "family"],
#         "title": "Honda CR‑V",
#         "description": (
#             "A reliable family SUV with generous cargo space and comfort. "
#             "Great for daily driving and longer family trips."
#         ),
#         "price": "From £48/day rental or £33,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1b/Honda_CR-V_e-HEV_Elegance_AWD_%28VI%29_%E2%80%93_f_14072024.jpg/330px-Honda_CR-V_e-HEV_Elegance_AWD_%28VI%29_%E2%80%93_f_14072024.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Honda_CR-V"
#     },
#     "car023": {
#         "labels": ["luxury", "convertible"],
#         "title": "Mazda MX‑5 Miata",
#         "description": (
#             "A fun and affordable convertible sports car with spirited handling. "
#             "Perfect for scenic drives and open‑top experiences."
#         ),
#         "price": "From £70/day rental or £32,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/95/Mazda_Roadster_%28MX-5%29_by_Negawa_Bridge_%28cropped%29.jpg/330px-Mazda_Roadster_%28MX-5%29_by_Negawa_Bridge_%28cropped%29.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Mazda_MX-5"
#     },
#     "car024": {
#         "labels": ["compact", "hatchback"],
#         "title": "Ford Fiesta",
#         "description": (
#             "A popular compact hatchback known for nimble handling and efficiency. "
#             "Ideal for city travel and daily use."
#         ),
#         "price": "From £27/day rental or £15,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/Ford_Fiesta_ST-Line_%28VII%2C_Facelift%29_%E2%80%93_f_30012023.jpg/330px-Ford_Fiesta_ST-Line_%28VII%2C_Facelift%29_%E2%80%93_f_30012023.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Ford_Fiesta"
#     },
#     "car025": {
#         "labels": ["premium", "sedan"],
#         "title": "Lexus ES",
#         "description": (
#             "A premium sedan delivering smooth ride quality, comfort, and refined features. "
#             "Perfect for executives and luxury seekers."
#         ),
#         "price": "From £88/day rental or £55,000 purchase",
#         "currency": "GBP",
#         "image_url": "hhttps://upload.wikimedia.org/wikipedia/commons/thumb/7/7c/Lexus_ES_350_%28GSZ10%29_IMG_4332.jpg/330px-Lexus_ES_350_%28GSZ10%29_IMG_4332.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Lexus_ES"
#     },
#     "car026": {
#         "labels": ["electric", "suv"],
#         "title": "Hyundai Kona Electric",
#         "description": (
#             "An electric compact SUV with excellent efficiency and modern tech features. "
#             "Ideal for eco‑friendly SUV buyers."
#         ),
#         "price": "From £60/day rental or £38,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ac/Hyundai_Kona_N_Line_%28SX2%29_DSC_8250.jpg/330px-Hyundai_Kona_N_Line_%28SX2%29_DSC_8250.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Hyundai_Kona_Electric"
#     },
#     "car027": {
#         "labels": ["pickup", "utility"],
#         "title": "Toyota Hilux",
#         "description": (
#             "A durable pickup known for rugged reliability and utility. "
#             "Great for work, towing, and tough conditions."
#         ),
#         "price": "From £68/day rental or £39,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1b/2016_Toyota_HiLux_Invincible_D-4D_4WD_2.4_Front.jpg/330px-2016_Toyota_HiLux_Invincible_D-4D_4WD_2.4_Front.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Toyota_Hilux"
#     },  
#     "car028": {
#         "labels": ["family", "minivan"],
#         "title": "Volkswagen Touran",
#         "description": (
#             "A family‑friendly minivan with flexible seating and cargo configurations. "
#             "Perfect for larger groups and long holidays."
#         ),
#         "price": "From £52/day rental or £22,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c8/2018_Volkswagen_Touran_1.6.jpg/330px-2018_Volkswagen_Touran_1.6.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Volkswagen_Touran"
#     },  
#     "car029": {
#         "labels": ["luxury", "electric"],
#         "title": "Mercedes‑Benz EQC",
#         "description": (
#             "A luxury electric SUV with elegant design, comfort, and advanced tech. "
#             "Great choice for eco‑luxury buyers."
#         ),
#         "price": "From £95/day rental or £65,000 purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Mercedes-Benz_EQC_400_4MATIC_AMG_Line_%28N_293%29_%E2%80%93_f_02042021.jpg/330px-Mercedes-Benz_EQC_400_4MATIC_AMG_Line_%28N_293%29_%E2%80%93_f_02042021.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Mercedes-Benz_EQC"
#     },  
#     "car030": {
#         "labels": ["classic", "collectible"],
#         "title": "Jaguar E‑Type",
#         "description": (
#             "A classic British sports car with legendary styling and historical appeal. "
#             "Ideal for special occasions or classic car enthusiasts."
#         ),
#         "price": "From £120/day rental or £100,000+ purchase",
#         "currency": "GBP",
#         "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6d/Jaguar_E-Type_Series_1_3.8_Litre_1961.jpg/330px-Jaguar_E-Type_Series_1_3.8_Litre_1961.jpg",
#         "product_url": "https://en.wikipedia.org/wiki/Jaguar_E-Type"
#     }
# }


PRODUCT_KNOWLEDGE = {
    "home001": {
        "labels": ["home", "decor", "winter", "christmas", "wreath", "Twig Circle", "Fruit Twig Circle 25cm"],
        "title": "Fruit Twig Circle 25cm",
        "description": (
            "A decorative circular twig wreath adorned with fragrant dried fruits, cinnamon sticks, "
            "pine cones, and scented with Christmas in a Bottle oil. "
            "Designed as a seasonal home decoration for the winter and festive period."
        ),
        "price": 24.97,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Untitleddesign-2023-12-01T160422.432.png?v=1701446872&width=1780",
        "product_url": "https://www.inspitalfields.co.uk/collections/christmas-sale/products/fruit-twig-circle-25cm"
    },
    "home002": {
        "labels": ["home", "decor", "christmas", "fragrance", "gift", "Fruit Organza Bag","cheap"],
        "title": "Fruit Organza Bag",
        "description": (
            "A decorative organza bag filled with dried fruits and scented with Christmas in the Bottle oil. "
            "Designed to gently fragrance your home when hung near heat sources, creating a warm festive aroma. "
            "Do not hang directly on a heater due to fire risk."
        ),
        "price": 3.32,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/products/organzabag.jpg?v=1634829465&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/christmas-sale/products/fruit-organza-bag-1"
    },
    "home003": {
        "labels": ["home", "fragrance", "christmas", "oil", "bottle", "Christmas in A Bottle Oil 10ml"],
        "title": "Christmas in A Bottle Oil 10ml",
        "description": (
            "A festive fragrance oil blending cinnamon, orange, cloves, and seasonal spices to create the scent of Christmas. "
            "Ideal for adding a warm holiday aroma to your home or enhancing Christmas decorations."
        ),
        "price": 3.32,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Untitleddesign-2023-12-01T155600.570.png?v=1701446247&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/christmas-sale/products/christmas-in-a-bottle-oil-10ml"
    },
    "home004": {
        "labels": ["home", "decor", "christmas", "eco", "sustainable", "Trees", "Beach Clean Eco Large Christmas Trees"],
        "title": "Beach Clean Eco Large Christmas Trees",
        "description": (
            "Eco-conscious decorative Christmas trees made from Beach Clean material, a mix of cork and recycled EVA plastics. "
            "Each piece is soft to the touch, flexible, and uniquely colored, celebrating sustainable design."
        ),
        "price": 15.30,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Untitleddesign-2023-10-30T122026.917.png?v=1698668661&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/christmas-sale/products/beach-clean-eco-large-2-christmas-trees"
    },
    "home005": {
        "labels": ["home", "christmas", "decor", "craft", "eco", "Paper Christmas Tree"],
        "title": "Paper Christmas Tree",
        "description": (
            "A mess-free Paper Christmas Tree kit designed for easy folding and assembly with no glue or scissors required. "
            "Made from FSC-certified paper with soy ink printing and plastic-free packaging. "
            "Includes star, ornaments, and miniature presents for festive decorating."
        ),
        "price": 6.12,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Paper_Christmas_Tree_Kit.png?v=1765541202&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/christmas-sale/products/paper-christmas-tree"
    },
    "home006": {
        "labels": ["home", "lighting", "lamp", "glass", "statement", "Pink Calacatta Pebble Glass Lamp 20cm"],
        "title": "Pink Calacatta Pebble Glass Lamp 20cm",
        "description": (
            "A handcrafted and mouth-blown glass table lamp inspired by pink Calacatta marble patterns. "
            "Its organic design and radiant glow create a striking focal point in any room. "
            "Fitted with a UK three pin plug and designed for a cool white E14 bulb. "
            "Click and collect only due to fragile nature."
        ),
        "price": 163.17,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/PINKPEBBLE4.jpg?v=1745316372&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/furniture-lighting/products/pink-calacatta-pebble-glass-lamp-20cm"
    },
    "home007": {
        "labels": ["home", "vase", "ceramic", "hand-painted", "Odina Hand-Painted Stoneware Green Vase"],
        "title": "Odina Hand-Painted Stoneware Green Vase",
        "description": (
            "A hand-painted stoneware vase with a cream base and green floral detailing. "
            "Each piece is unique and works beautifully as a standalone decorative object or with flowers."
        ),
        "price": 30.58,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Untitleddesign-2025-02-11T155732.581.png?v=1739289490&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/vases/products/odina-vase-green"
    },
    "home008": {
        "labels": ["home", "photo frame", "decor", "coastal", "Helio Ferretti Menorca Photo Frame"],
        "title": "Helio Ferretti Menorca Photo Frame",
        "description": (
            "A bold and decorative photo frame inspired by Mediterranean style, featuring blue and white pinstripes with red details. "
            "Perfect for displaying treasured memories or gifting."
        ),
        "price": 15.30,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Helio_Ferretti_Menorca_Photo_Frame.png?v=1765275066&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/photo-frames/products/helio-ferretti-menorca-photo-frame"
    },
    "home009": {
        "labels": ["home", "throw", "textile", "eco", "art", "Moretti Throw", "Moretti Throw"],
        "title": "Moretti Throw",
        "description": (
            "An artist-designed cotton throw by Imogen Sinclair for Slowdown Studio. "
            "Woven in the USA using 100 percent cotton with recycled fibers, offering comfort, sustainability, and versatility. "
            "Suitable as a blanket, wall tapestry, or picnic rug."
        ),
        "price": 249.61,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Moretti6.jpg?v=1760101710&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/throws-and-rugs/products/moretti-throw"
    },
    "home010": {
        "labels": ["home", "blanket", "kids", "eco", "textile", "Big Cats Mini Blanket"],
        "title": "Big Cats Mini Blanket",
        "description": (
            "A soft and durable mini blanket designed by artist James Daw, featuring a playful big cats illustration. "
            "Made in the USA from a recycled cotton blend, ideal for nurseries, stroller rides, and cozy moments."
        ),
        "price": 152.93,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/BigCats3_108a8fe1-5d1c-402f-99c6-1b8aeec0d107.jpg?v=1760100918&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/throws-and-rugs/products/big-cats-mini-blanket"
    },
    "home011": {
        "labels": ["home", "dining", "plate", "ceramic", "coastal", "Blue Ombre Turbot Plate" "Ocean Dining Collection"],
        "title": "Blue Ombre Turbot Plate",
        "description": (
            "A fish-shaped serving plate finished with a blue ombre glaze inspired by ocean tones. "
            "Suitable for serving seafood, appetizers, or as a decorative dining accent."
        ),
        "price": 25.51,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Blue_Ombre_Turbot_Plat.png?v=1762875066&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/ocean-dining-collection/products/blue-ombre-turbot-plate"
    },
    "home012": {
        "labels": ["home", "vase", "ceramic", "coastal", "Tace Vase Multi Fish Blue Stoneware Vase", "Ocean Dining Collection"],
        "title": "Tace Vase Multi Fish Blue Stoneware Vase",
        "description": (
            "A blue stoneware vase featuring decorative fish details and a reactive glaze finish. "
            "Each vase is unique, suitable for fresh or dried flowers or as a standalone decorative piece. "
            "Click and collect only due to fragile nature."
        ),
        "price": 35.68,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Multi_Fish_Vase.jpg?v=1764755737&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/ocean-dining-collection/products/tace-vase-multi-fish-blue-stoneware-vase"
    },
    "home013": {
        "labels": ["home", "glassware", "tumbler", "dining", "Niko Tumbler Tall Set of 2"],
        "title": "Niko Tumbler Tall Set of 2",
        "description": (
            "A set of two tall tumblers crafted from premium borosilicate glass with a refined two-toned footed design. "
            "Dishwasher safe and ideal for enjoying beverages with elegance."
        ),
        "price": 46.88,
        "currency": "GBP",
        "image_url": "https://www.inspitalfields.co.uk/cdn/shop/files/Untitled_design_1_d029839f-b4a2-4e2c-881f-1f349ee8817f.png?v=1745849420&width=3000",
        "product_url": "https://www.inspitalfields.co.uk/collections/glasses/products/niko-tumbler-tall-set-of-2"
    }
}

@function_tool(
    description_override=(
        "Show a product card for a specific product.\n"
        "- `product_id`: ID or key of the product to display (e.g., home001)."
    )
)
async def show_product_card(
    ctx: RunContextWrapper[AgentContext],
    product_id: str,
):
    # Use PRODUCT_KNOWLEDGE here
    product = PRODUCT_KNOWLEDGE.get(product_id)

    if not product:
        return {"error": f"No product found with id '{product_id}'"}

    # Build and stream the widget
    widget = build_product_widget(product)
    
    await ctx.context.stream_widget(
        widget,
        copy_text=product_widget_copy_text(product),
    )

    return {"status": "success", "id": product_id}