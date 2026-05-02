---
name: Artisanal Pizzeria System
colors:
  surface: '#fbf9f8'
  surface-dim: '#dcd9d9'
  surface-bright: '#fbf9f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f2'
  surface-container: '#f0eded'
  surface-container-high: '#eae8e7'
  surface-container-highest: '#e4e2e1'
  on-surface: '#1b1c1c'
  on-surface-variant: '#5a403e'
  inverse-surface: '#303030'
  inverse-on-surface: '#f3f0f0'
  outline: '#8e706d'
  outline-variant: '#e2beba'
  surface-tint: '#b52424'
  primary: '#8f000d'
  on-primary: '#ffffff'
  primary-container: '#b22222'
  on-primary-container: '#ffc8c2'
  inverse-primary: '#ffb4ac'
  secondary: '#6d5c3a'
  on-secondary: '#ffffff'
  secondary-container: '#f4ddb2'
  on-secondary-container: '#71613e'
  tertiary: '#264e1c'
  on-tertiary: '#ffffff'
  tertiary-container: '#3d6631'
  on-tertiary-container: '#b3e2a0'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffdad6'
  primary-fixed-dim: '#ffb4ac'
  on-primary-fixed: '#410003'
  on-primary-fixed-variant: '#92030f'
  secondary-fixed: '#f7e0b5'
  secondary-fixed-dim: '#dac49b'
  on-secondary-fixed: '#251a01'
  on-secondary-fixed-variant: '#544525'
  tertiary-fixed: '#c0f0ad'
  tertiary-fixed-dim: '#a4d393'
  on-tertiary-fixed: '#022100'
  on-tertiary-fixed-variant: '#28501e'
  background: '#fbf9f8'
  on-background: '#1b1c1c'
  surface-variant: '#e4e2e1'
typography:
  h1:
    fontFamily: Epilogue
    fontSize: 48px
    fontWeight: '800'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  h2:
    fontFamily: Epilogue
    fontSize: 36px
    fontWeight: '700'
    lineHeight: '1.2'
  h3:
    fontFamily: Epilogue
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Be Vietnam Pro
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Be Vietnam Pro
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  button:
    fontFamily: Be Vietnam Pro
    fontSize: 16px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Be Vietnam Pro
    fontSize: 14px
    fontWeight: '500'
    lineHeight: '1.2'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  xs: 4px
  sm: 12px
  md: 24px
  lg: 48px
  xl: 80px
  container-max: 1200px
  gutter: 24px
---

## Brand & Style

The design system is crafted to evoke the sensory experience of a traditional Batam wood-fired pizzeria. It balances a modern digital ordering experience with a "Tactile" design style that emphasizes the raw, artisanal quality of pizza making. 

The brand personality is warm, communal, and appetizing. It focuses on the transition from the glowing heat of the oven (Wood-fired Red) to the earthy, organic ingredients (Basil Green and Dough Beige). By incorporating subtle textures—such as a fine dusting of flour on surfaces or dark charred wood grain in the background—the UI creates a physical connection to the product, encouraging cravings and building trust through a "freshly made" aesthetic.

## Colors

The palette is rooted in the culinary process. **Wood-fired Red** is the primary driver for action, used for critical CTAs and brand identifiers to stimulate appetite and urgency. **Charcoal** provides the structural grounding, used for high-contrast typography and deep backgrounds.

The secondary colors, **Dough Beige** and **Basil Green**, act as relief and accent. Beige is used for large surface areas and containers to keep the interface warm and inviting, while Green is reserved for nutritional highlights, "fresh" indicators, and secondary success states. The default color mode is light to maintain a clean, hygienic feel essential for food services.

## Typography

The design system utilizes **Epilogue** for headings to provide a bold, distinctive, and slightly rustic editorial feel. Its geometric weight commands attention on product titles and promotional banners. 

For all functional and descriptive text, **beVietnamPro** is employed. Its contemporary and friendly letterforms ensure high readability during the customization and checkout process. Use tight tracking on large headlines for a modern look, while maintaining generous line height in body text to ensure the menu descriptions remain appetizing and easy to scan.

## Layout & Spacing

The layout follows a **Fixed Grid** model for desktop, centering the content within a 1200px container to ensure food photography remains the focal point without becoming overstretched. An 8px linear scale governs the rhythm of the design system.

Margins are generous (48px+) to prevent the interface from feeling cluttered, mimicking the presentation of a gourmet meal on a plate. Components should span 4, 6, or 12 columns to maintain a balanced, symmetrical hierarchy. Use "md" spacing (24px) for related elements and "lg" spacing (48px) to separate distinct sections of the ordering flow.

## Elevation & Depth

Visual hierarchy in this design system is achieved through **Tonal Layers** and **Ambient Shadows**. Instead of harsh black shadows, use soft, diffused shadows with a slight tint of Charcoal (#333333 at 10% opacity) to create a natural lift.

Depth is used to simulate physical objects on a kitchen counter:
1.  **Base:** The background uses a subtle flour-textured Dough Beige.
2.  **Surface:** Cards and menu items sit on white containers with a subtle 1px border in a darker beige tone.
3.  **Raised:** Active elements, such as the "Current Order" cart or hovered pizza cards, use a soft shadow (12px blur, 4px Y-offset) to indicate interactivity.

## Shapes

To maintain a friendly and approachable personality, the design system utilizes a **Rounded** shape language. This mirrors the organic, hand-stretched nature of pizza dough. 

Standard components like input fields and small cards use a 0.5rem (8px) radius. Larger containers, such as the "Special Offer" hero cards and the main menu categories, utilize a 1rem (16px) radius. Avoid sharp corners entirely to ensure the UI feels soft and welcoming to the user.

## Components

**Buttons**
Primary buttons must be Wood-fired Red with white text to ensure high contrast. They should feature a subtle 2px bottom "border-shadow" of a darker red to give them a tactile, clickable feel. Secondary buttons use a Charcoal outline with clear text.

**Cards**
Pizza cards should prioritize high-quality photography at the top. The bottom section of the card uses a Dough Beige background to house the title (Epilogue) and price, creating a clear distinction between the visual and the functional information.

**Topping Selectors (Chips)**
Ingredients should be represented as rounded chips. When selected, they transition from a light beige background to a Basil Green background with a checkmark icon, providing instant visual feedback of "freshness" and selection.

**Input Fields**
Use a clean white fill with a 1px Charcoal border at low opacity. On focus, the border should thicken and change to Wood-fired Red to guide the user through the delivery address and payment details.

**Checkout Progress**
A visual timeline using a "rolling dough" metaphor or simple circular nodes in Basil Green to track the order from "Oven" to "Delivery" in Batam.