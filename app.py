# import streamlit as st
# import streamlit.components.v1 as components
# import base64

# # --- 1. HTML and JavaScript for the Crackling Effect ---
# # This code defines a full-screen canvas and a particle system 
# # that simulates crackling fireworks on mouse click.
# # It is embedded using st.components.v1.html.
# html_content = """
# <!DOCTYPE html>
# <html>
# <head>
# <title>Fireworks Canvas</title>
# <style>
#     /* Ensure the body is black and margins are removed inside the iframe */
#     body { margin: 0; overflow: hidden; background-color: #000; }
#     /* The canvas takes up 100% of the iframe size */
#     #fireworksCanvas { display: block; }
# </style>
# </head>
# <body>
# <canvas id="fireworksCanvas"></canvas>
# <script>
#     const canvas = document.getElementById('fireworksCanvas');
#     const ctx = canvas.getContext('2d');
#     let particles = [];
#     // Colors for a lightning/cracker effect (gold, orange, red, white, light blue)
#     const colors = ['#FFD700', '#FFA500', '#FF4500', '#FFFFFF', '#ADD8E6'];

#     function resizeCanvas() {
#         canvas.width = window.innerWidth;
#         canvas.height = window.innerHeight;
#     }

#     // Particle class to handle individual spark behavior
#     class Particle {
#         constructor(x, y, color) {
#             this.x = x;
#             this.y = y;
#             this.color = color;
#             this.radius = Math.random() * 2 + 1;
#             // Explosive initial velocity
#             this.velocity = {
#                 x: Math.random() * 10 - 5,
#                 y: Math.random() * 10 - 5
#             };
#             this.alpha = 1;
#             this.friction = 0.98; // Slows down movement
#             this.gravity = 0.1; // Pulls sparks down
#         }

#         draw() {
#             ctx.save();
#             ctx.globalAlpha = this.alpha;
#             ctx.beginPath();
#             ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2, false);
#             ctx.fillStyle = this.color;
#             ctx.fill();
#             ctx.restore();
#         }

#         update() {
#             // Apply friction and gravity
#             this.velocity.x *= this.friction;
#             this.velocity.y *= this.friction;
#             this.velocity.y += this.gravity;
#             // Update position
#             this.x += this.velocity.x;
#             this.y += this.velocity.y;
#             // Fade out
#             this.alpha -= 0.01;
#             this.draw();
#         }
#     }

#     // Function to create a new firework burst
#     function createFirework(x, y) {
#         const particleCount = 100;
#         const color = colors[Math.floor(Math.random() * colors.length)];
#         for (let i = 0; i < particleCount; i++) {
#             const p = new Particle(x, y, color);
#             particles.push(p);
#         }
#     }

#     // Main animation loop
#     function animate() {
#         requestAnimationFrame(animate);
#         // Dim the canvas slightly for a trailing effect (creates the glow)
#         ctx.fillStyle = 'rgba(0, 0, 0, 0.08)';
#         ctx.fillRect(0, 0, canvas.width, canvas.height);

#         // Update and filter particles
#         for (let i = 0; i < particles.length; i++) {
#             particles[i].update();
#         }
#         particles = particles.filter(p => p.alpha > 0);
#     }

#     // Event listeners
#     window.addEventListener('resize', resizeCanvas);
#     canvas.addEventListener('click', (event) => {
#         // Create a firework burst where the user clicks
#         createFirework(event.clientX, event.clientY);
#     });

#     // Initialize
#     resizeCanvas();
#     animate();
#     // Start with a small burst in the center for the initial effect
#     createFirework(canvas.width / 2, canvas.height / 2);
# </script>
# </body>
# </html>
# """

# # --- 2. Streamlit App Configuration ---

# # Set a wide layout and a dark page title
# st.set_page_config(
#     layout="wide", 
#     page_title="Lightning Cracker Story", 
#     initial_sidebar_state="collapsed"
# )

# # Inject custom CSS to make the main Streamlit background dark
# # and style the overlaying text container
# st.markdown("""
# <style>
#     /* Main Streamlit App Background to match the canvas background */
#     .stApp {
#         background-color: #0d1117; 
#         color: #FFFFFF;
#         font-family: 'Inter', sans-serif;
#     }
    
#     /* Center the story text and make it prominent */
#     .story-container {
#         position: relative;
#         z-index: 1000; /* Ensure it's above the embedded component/iframe */
#         text-align: center;
#         margin: 20px auto;
#         padding: 30px;
#         background: rgba(255, 255, 255, 0.1); /* Slightly transparent background for the text box */
#         border-radius: 12px;
#         max-width: 700px;
#         border: 2px solid #FFD700; /* Gold border */
#         box-shadow: 0 0 30px rgba(255, 215, 0, 0.5); /* Glowing effect */
#     }
#     .story-container h3 {
#         color: #FFD700; /* Gold color */
#         font-size: 2.5em;
#         margin-bottom: 15px;
#         font-weight: 700;
#         text-shadow: 0 0 10px #FFD700;
#     }
#     .story-container p {
#         font-size: 1.1em;
#         line-height: 1.6;
#     }
# </style>
# """, unsafe_allow_html=True)


# # --- 3. Embed the Visual Effect ---

# st.header("", divider="yellow") # Visual separator

# # Embed the interactive canvas component. 
# # It takes up a large portion of the page height.
# components.html(
#     html_content,
#     height=500, # Adjust height as needed
#     scrolling=False
# )

# # --- 4. Display the Overlaid Story/Sorry Text ---

# # Use st.markdown with the custom CSS class to display the text box 
# # over the area where the visual effect is happening.
# st.markdown("""
# <div class="story-container">
#     <h3>Sorry Khushi </h3>
#     <p>
#         I am truly sorry. I know words aren't enough, so I created this dramatic display to reflect how much my actions impacted things. 
#         Each crackle is a moment of regret, and the final glow represents my hope for a fresh start. 
#     </p>
#     <p>
#         It’s a story of mistakes, redemption, and the explosive realization that some things are too important to take for granted.
#     </p>
#     <p style='color: #ADD8E6; margin-top: 25px; font-weight: 600;'>
#         ⚡️ Click anywhere on the dark area above to ignite the lightning crackles! ⚡️
#     </p>
# </div>
# """, unsafe_allow_html=True)

# # Add some space at the bottom
# st.empty()
# st.empty()
# st.empty()










import streamlit as st
import streamlit.components.v1 as components
import base64

# --- 1. HTML and JavaScript for the Crackling Effect ---
# This code defines a full-screen canvas and a particle system 
# that simulates crackling fireworks on mouse click.
# It is embedded using st.components.v1.html.
html_content = """
<!DOCTYPE html>
<html>
<head>
<title>Fireworks Canvas</title>
<style>
    /* Ensure the body is black and margins are removed inside the iframe */
    body { margin: 0; overflow: hidden; background-color: #000; }
    /* The canvas takes up 100% of the iframe size */
    #fireworksCanvas { display: block; }
</style>
</head>
<body>
<canvas id="fireworksCanvas"></canvas>
<script>
    const canvas = document.getElementById('fireworksCanvas');
    const ctx = canvas.getContext('2d');
    let particles = [];
    // Colors for a lightning/cracker effect (gold, orange, red, white, light blue)
    const colors = ['#FFD700', '#FFA500', '#FF4500', '#FFFFFF', '#ADD8E6'];

    function resizeCanvas() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }

    // Particle class to handle individual spark behavior
    class Particle {
        constructor(x, y, color) {
            this.x = x;
            this.y = y;
            this.color = color;
            this.radius = Math.random() * 2 + 1;
            // Explosive initial velocity
            this.velocity = {
                x: Math.random() * 10 - 5,
                y: Math.random() * 10 - 5
            };
            this.alpha = 1;
            this.friction = 0.98; // Slows down movement
            this.gravity = 0.1; // Pulls sparks down
        }

        draw() {
            ctx.save();
            ctx.globalAlpha = this.alpha;
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2, false);
            ctx.fillStyle = this.color;
            ctx.fill();
            ctx.restore();
        }

        update() {
            // Apply friction and gravity
            this.velocity.x *= this.friction;
            this.velocity.y *= this.friction;
            this.velocity.y += this.gravity;
            // Update position
            this.x += this.velocity.x;
            this.y += this.velocity.y;
            // Fade out
            this.alpha -= 0.01;
            this.draw();
        }
    }

    // Function to create a new firework burst
    function createFirework(x, y) {
        const particleCount = 100;
        const color = colors[Math.floor(Math.random() * colors.length)];
        for (let i = 0; i < particleCount; i++) {
            const p = new Particle(x, y, color);
            particles.push(p);
        }
    }

    // Main animation loop
    function animate() {
        requestAnimationFrame(animate);
        // Dim the canvas slightly for a trailing effect (creates the glow)
        ctx.fillStyle = 'rgba(0, 0, 0, 0.08)';
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // Update and filter particles
        for (let i = 0; i < particles.length; i++) {
            particles[i].update();
        }
        particles = particles.filter(p => p.alpha > 0);
    }

    // Event listeners
    window.addEventListener('resize', resizeCanvas);
    canvas.addEventListener('click', (event) => {
        // Create a firework burst where the user clicks
        createFirework(event.clientX, event.clientY);
    });

    // Initialize
    resizeCanvas();
    animate();
    // Start with a small burst in the center for the initial effect
    createFirework(canvas.width / 2, canvas.height / 2);
</script>
</body>
</html>
"""

# --- 2. Streamlit App Configuration ---

# Set a wide layout and a dark page title
st.set_page_config(
    layout="wide", 
    page_title="Lightning Cracker Story", 
    initial_sidebar_state="collapsed"
)

# Inject custom CSS to make the main Streamlit background dark
# and style the overlaying text container
st.markdown("""
<style>
    /* Main Streamlit App Background to match the canvas background */
    .stApp {
        background-color: #0d1117; 
        color: #FFFFFF;
        font-family: 'Inter', sans-serif;
    }
    
    /* Center the story text and make it prominent */
    .story-container {
        position: relative;
        z-index: 1000; /* Ensure it's above the embedded component/iframe */
        text-align: center;
        margin: 20px auto;
        padding: 30px;
        background: rgba(255, 255, 255, 0.1); /* Slightly transparent background for the text box */
        border-radius: 12px;
        max-width: 700px;
        border: 2px solid #FFD700; /* Gold border */
        box-shadow: 0 0 30px rgba(255, 215, 0, 0.5); /* Glowing effect */
    }
    .story-container h3 {
        color: #FFD700; /* Gold color */
        font-size: 2.5em;
        margin-bottom: 15px;
        font-weight: 700;
        text-shadow: 0 0 10px #FFD700;
    }
    .story-container p {
        font-size: 1.1em;
        line-height: 1.6;
    }
</style>
""", unsafe_allow_html=True)


# --- 3. Embed the Visual Effect ---

# Embed the interactive canvas component. 
# It takes up a large portion of the page height.
components.html(
    html_content,
    height=500, # Adjust height as needed
    scrolling=False
)

# --- 4. Display the Overlaid Story/Sorry Text ---

# Use st.markdown with the custom CSS class to display the text box 
# over the area where the visual effect is happening.
st.markdown("""
<div class="story-container">
    <h3>Sorry Khushi</h3>
    <p>
        I am truly sorry. I know words aren't enough, so I created this dramatic display to reflect how much my actions impacted things. 
        Each crackle is a moment of regret, and the final glow represents my hope for a fresh start. 
    </p>
    <p>
        Please mafh kardo na abb se nhi kru ga koi bhi glti I am sorry bae. I love you. 
    </p>
    <p style='color: #ADD8E6; margin-top: 25px; font-weight: 600;'>
        ⚡️ Click anywhere on the dark area above to ignite the lightning crackles! ⚡️
    </p>
</div>
""", unsafe_allow_html=True)

# Add some space at the bottom
st.empty()
st.empty()
st.empty()
