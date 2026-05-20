name: CMAE Management System
colors:
  surface: '#fff8f8'
  surface-dim: '#e8d5db'
  surface-bright: '#fff8f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#fff0f4'
  surface-container: '#fce9ef'
  surface-container-high: '#f6e3e9'
  surface-container-highest: '#f0dee3'
  on-surface: '#23191d'
  on-surface-variant: '#544249'
  inverse-surface: '#382d32'
  inverse-on-surface: '#ffecf1'
  outline: '#877179'
  outline-variant: '#dac0c9'
  surface-tint: '#a13470'
  primary: '#9e326d'
  on-primary: '#ffffff'
  primary-container: '#bd4b87'
  on-primary-container: '#fffbff'
  inverse-primary: '#ffafd2'
  secondary: '#5b5d72'
  on-secondary: '#ffffff'
  secondary-container: '#e0e0fa'
  on-secondary-container: '#616378'
  tertiary: '#1d6a03'
  on-tertiary: '#ffffff'
  tertiary-container: '#398421'
  on-tertiary-container: '#f8ffef'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffd8e7'
  primary-fixed-dim: '#ffafd2'
  on-primary-fixed: '#3d0025'
  on-primary-fixed-variant: '#831a57'
  secondary-fixed: '#e0e0fa'
  secondary-fixed-dim: '#c4c5dd'
  on-secondary-fixed: '#181a2c'
  on-secondary-fixed-variant: '#444559'
  tertiary-fixed: '#a4f785'
  tertiary-fixed-dim: '#89da6c'
  on-tertiary-fixed: '#042100'
  on-tertiary-fixed-variant: '#135200'
  background: '#fff8f8'
  on-background: '#23191d'
  surface-variant: '#f0dee3'
typography:
  h1:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
  h2:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  h3:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.5'
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.02em
  data-tabular:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: '1.4'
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
  lg: 40px
  xl: 64px
  gutter: 24px
  sidebar-width: 280px
---

## Brand & Style

The design system is built to balance the empathetic, human-centric mission of an educational institution with the high-efficiency requirements of a management platform. It adopts a **Corporate / Modern** style that prioritizes clarity and organization without appearing cold or overly industrial.

The brand personality is defined by:
- **Trust & Reliability:** Providing a stable environment for sensitive student data.
- **Accessibility:** Ensuring information is legible and navigable for a diverse range of users, from administrators to educators.
- **Warmth:** Utilizing the vibrant magenta from the logo to provide a friendly, welcoming atmosphere that softens the "software" feel.

The interface utilizes a modular logic where content is grouped into logical containers, reducing cognitive load during complex data entry or reporting tasks.

## Colors

The color palette for this design system is anchored by the logo's signature magenta, used strategically for primary actions and brand presence.

- **Primary (#C3508C):** Used for call-to-action buttons, active states, and key navigational highlights. It provides the "heart" of the system.
- **Secondary (#1A1C2E):** A deep, professional navy-charcoal used for text and heavy structural elements like sidebars or headers. This provides the necessary "grounding" for the vibrant primary.
- **Neutrals:** A spectrum of light grays is used to define the "Modular" feel. The main background is a very soft gray (#F8F9FA), allowing pure white (#FFFFFF) cards and containers to pop forward visually.
- **Semantic Colors:** Success, error, and warning colors are slightly desaturated to maintain harmony with the primary magenta.

## Typography

This design system uses **Inter** exclusively to ensure maximum readability in data-dense environments. Its tall x-height and clean apertures make it ideal for the complex forms and tables found in school management.

- **Headlines:** Use a bold weight and the secondary charcoal color to establish a clear hierarchy.
- **Data Labels:** Small, semi-bold, and often in a slightly lighter gray to distinguish them from the actual user-inputted data.
- **Tabular Data:** For data tables, a specific 13px size is utilized to maximize information density without sacrificing legibility.
- **Contrast:** Ensure all text passes WCAG AA standards against their respective backgrounds, particularly when using the magenta primary for text links.

## Layout & Spacing

The layout philosophy follows a **Fluid Grid** system inside a 12-column framework. Content is organized into "Modules" or cards that stretch to fill their containers.

- **The Dashboard:** Features a fixed left-hand sidebar for primary navigation, with a fluid content area for data and forms.
- **Spacing Rhythm:** Based on an 8px scale. 24px is the standard margin for containers, while 12px and 16px are used for internal element grouping.
- **Form Layouts:** Complex forms should use a 2-column or 3-column layout on desktop to prevent long, fatiguing line lengths, moving to a single column on tablet/mobile.

## Elevation & Depth

This design system uses **Tonal Layers** combined with **Ambient Shadows** to create a structured sense of depth.

- **Level 0 (Background):** Neutral light gray (#F8F9FA).
- **Level 1 (Cards/Modules):** Pure white surfaces with a very soft, diffused shadow (15% opacity, 10px blur, 4px offset).
- **Level 2 (Modals/Popovers):** Higher contrast shadows (25% opacity) to signify immediate importance and focus. 
- **Interactive States:** Buttons and clickable cards may use a slight lift (increased shadow) or a subtle 1px border of the primary color on hover to indicate interactivity.

## Shapes

To achieve the "friendly but structured" feel, the system uses **Roundedness Level 2**.

- **Standard Elements (Buttons, Inputs, Cards):** 8px (0.5rem) corner radius. This provides a soft, modern look that isn't as aggressive as sharp corners nor as casual as full pill shapes.
- **Large Containers (Modals, Large Cards):** 16px (1rem) corner radius to emphasize the modularity of the layout.
- **Status Indicators:** Small tags or badges may use a full pill-shape (circular ends) to distinguish them from interactive buttons.

## Components

The components in this design system are designed for high-frequency use and accessibility.

- **Data Tables:** Feature light-gray zebra striping. Headers are sticky and use the secondary color with white text or a light-gray background with bold dark text. Row hovering is essential for tracking data across columns.
- **Buttons:** 
  - *Primary:* Solid Magenta with white text.
  - *Secondary:* Outline Magenta or solid Navy.
  - *Tertiary:* Ghost style (text only) for low-priority actions.
- **Complex Forms:** Use top-aligned labels for better vertical scanning. Mandatory fields are marked with a magenta asterisk. Input fields use a 1px light gray border that turns magenta upon focus.
- **Tab Bars:** Use a simple underline style in the primary magenta color. The active tab label should be bolded.
- **Modals:** Centered, with a dark-tinted backdrop blur (backdrop-filter: blur(4px)). They should always include a clear "X" close button and a primary action in the bottom right.
- **Chips/Badges:** Used for student status (e.g., "Active", "Pending"). These use low-saturation background tints of the semantic colors with darker text for readability.