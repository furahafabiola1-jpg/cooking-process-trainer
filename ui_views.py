"""UI views for StepCook application."""
import re
import json
import difflib
import hashlib
from genai_client import generate_text
from recipes import _local_recipe_template, RECIPES


def _make_stable_key(text: str) -> str:
    """Create a stable hash key that's consistent across reruns."""
    return hashlib.md5(text.encode()).hexdigest()[:8]


def get_emoji_for_dish(dname: str) -> str:
    """Return emoji for a dish based on its name."""
    name = dname.lower()
    if 'egg' in name or 'mayai' in name:
        return '🍳'
    if 'rice' in name or 'mchele' in name or 'wali' in name:
        return '🍚'
    if 'chicken' in name or 'kuku' in name:
        return '🍗'
    if 'chips' in name or 'fries' in name or 'viazi' in name:
        return '🍟'
    if 'mandazi' in name:
        return '🍩'
    if 'beans' in name or 'maharage' in name:
        return '🥣'
    return '🥘'


def render_css(st):
    """Inject CSS styles for improved look."""
    st.markdown("""
    <style>
    :root { --accent: #2b6cb0; --muted:#6b7280; }
    .hero { background: linear-gradient(90deg,#fff7ed,#fff); padding:18px; border-radius:8px; margin-bottom:12px; }
    .hero h1 { margin:0; font-size:30px; color:var(--accent); }
    .hero .subtitle { margin:4px 0 0 0; color:var(--muted); }
    .card { background:white; border-radius:8px; padding:12px; box-shadow:0 2px 6px rgba(0,0,0,0.06); text-align:center; transition: transform 0.12s ease, box-shadow 0.12s ease }
    .card:hover { transform: translateY(-6px); box-shadow:0 8px 18px rgba(0,0,0,0.12) }
    .card-title { font-weight:700; color:#0b2747; margin-bottom:6px; }
    .card-body { color:var(--muted); font-size:13px }
    .steps-container { max-height:420px; overflow:auto; padding:6px; }
    .step-row { display:flex; gap:12px; align-items:flex-start; padding:10px; background:#fff; border-radius:6px; margin-bottom:8px; box-shadow:0 1px 3px rgba(0,0,0,0.04); }
    .step-row.active-step { background-color:#fee; border-left: 4px solid #e53e3e; }
    .step-index { background:var(--accent); color:white; width:30px; height:30px; display:flex; align-items:center; justify-content:center; border-radius:6px; font-weight:700 }
    .step-text { color:#111827 }
    .search-box input { width: 100%; padding:8px; border-radius:6px; border:1px solid #e5e7eb }
    .metric-card { background: linear-gradient(45deg, #f0f9ff, #e6f7ff); padding: 16px; border-radius: 8px; border-left: 4px solid #2b6cb0; }
    </style>
    """, unsafe_allow_html=True)


def menu_view(st):
    """Render the main menu view with dishes and AI assistant."""
    st.markdown("""
    <div class="hero">
        <h1>🍳 StepCook</h1>
        <p class="subtitle">Learn recipes step-by-step — select a dish to view steps or ask the AI for tips.</p>
    </div>
    """, unsafe_allow_html=True)

    language = st.session_state.language
    src = st.session_state.recipes if 'recipes' in st.session_state else RECIPES
    dishes = sorted(src.get(language, {}).keys())

    # Search/filter box
    q = st.text_input('Search dishes', value='', key='search_box')
    if q:
        qlow = q.lower()
        dishes = [d for d in dishes if qlow in d.lower()]

    # User progress and achievements panel
    with st.expander("📊 Your Cooking Progress", expanded=True):
        st.write(f"**Completed Recipes:** {len(st.session_state.completed_recipes)}")
        st.write(f"**Estimated Cooking Hours:** {st.session_state.cooking_hours}")
        progress_pct = min(100, len(st.session_state.completed_recipes) * 10)
        st.progress(progress_pct)

        if st.session_state.completed_recipes:
            st.write("**Recently Completed:**")
            for recipe in st.session_state.completed_recipes[-3:]:
                st.write(f"- ✅ {recipe}")

        # Achievement badges
        badges = []
        if len(st.session_state.completed_recipes) >= 5:
            badges.append("🏅 Chef Apprentice")
        if len(st.session_state.completed_recipes) >= 10:
            badges.append("🎖️ Sous Chef")
        if len(st.session_state.completed_recipes) >= 15:
            badges.append("👑 Head Chef")

        if badges:
            st.write("**Badges Earned:** " + " ".join(badges))

    # Dish cards grid
    left = st.columns([1])[0]
    with left:
        cols = st.columns(3)
        for idx, dish in enumerate(dishes):
            col = cols[idx % 3]
            emoji = get_emoji_for_dish(dish)
            card_html = f"""
            <div class='card'>
              <div class='card-title'>{emoji} {dish}</div>
              <div class='card-body'>
                <small>{len(src.get(language, {}).get(dish, []))} steps</small>
              </div>
            </div>
            """
            col.markdown(card_html, unsafe_allow_html=True)
            if col.button("View", key=f'dish_btn_{language}_{idx}'):
                st.session_state.dish = dish
                st.session_state.page = 'steps'

    # Teaching fundamentals section
    st.markdown("<hr/>", unsafe_allow_html=True)
    st.markdown("<div class='card' style='padding:16px;'> <div style='display:flex; justify-content:space-between; align-items:center;'> <div><strong style='font-size:18px'>🎓 Cooking Fundamentals</strong><div style='color:var(--muted); font-size:13px'>Learn essential cooking techniques and tips</div></div></div></div>", unsafe_allow_html=True)

    with st.expander("📚 Cooking Basics", expanded=False):
        st.markdown("""
        ### Essential Cooking Techniques
        - **Sautéing**: Cooking food quickly in a small amount of oil over medium-high heat
        - **Simmering**: Cooking in liquid just below boiling point (gentle bubbling)
        - **Roasting**: Cooking in an oven with dry heat, ideal for meats and vegetables
        - **Steaming**: Cooking with steam, preserves nutrients and flavors
        - **Braising**: Slow cooking in a small amount of liquid, great for tough cuts of meat
        - **Grilling**: Cooking over direct heat, creates distinctive flavor and texture
        """)

    # AI Assistant section
    st.markdown("<div class='card' style='padding:16px; margin-top:16px;'> <div style='display:flex; justify-content:space-between; align-items:center;'> <div><strong style='font-size:18px'>🤖 StepCook Assistant</strong><div style='color:var(--muted); font-size:13px'>Ask for recommendations — StepCook knows the available dishes.</div></div></div></div>", unsafe_allow_html=True)

    # Initialize session state for chat
    if 'recipes' not in st.session_state:
        st.session_state.recipes = {lang: dict(dmap) for lang, dmap in RECIPES.items()}

    # Orders summary
    if st.session_state.orders:
        st.markdown("**Current order:**")
        for oi, od in enumerate(st.session_state.orders):
            cols_o = st.columns([4, 1])
            cols_o[0].write(f"- {od}")
            if cols_o[1].button('Remove', key=f'remove_order_{oi}'):
                st.session_state.orders.pop(oi)

    # Chat messages display
    for i, msg in enumerate(st.session_state.chat_messages):
        role = msg.get('role', 'user')
        text = msg.get('text', '')
        if role == 'user':
            st.markdown(f"<div style='background:#f3f4f6;padding:12px;border-radius:6px;margin-bottom:12px;border-left:4px solid #6b7280'><strong style='color:#0b2747'>You:</strong> {text}</div>", unsafe_allow_html=True)
        else:
            raw_error = st.session_state.get('last_ai_error')
            error_indicators = ['ERROR calling Google GenAI:', 'Traceback', 'RESOURCE_EXHAUSTED', 'Quota', 'API key not valid']
            if raw_error or any(ind in text for ind in error_indicators):
                st.markdown("<div style='background:#fee; padding:8px; border-radius:6px; margin-bottom:6px'><strong>StepCook:</strong> Sorry — I couldn't reach the AI right now. Please try again later.</div>", unsafe_allow_html=True)
                raw = raw_error if raw_error else text
                with st.expander('AI error details', expanded=False):
                    st.text(raw)
                continue

            st.markdown(f"<div style='background:#eef2ff;padding:12px;border-radius:6px;margin-bottom:12px;border-left:4px solid #2b6cb0'><strong style='color:#0b2747'>StepCook:</strong></div>", unsafe_allow_html=True)
            st.markdown(text)

            # Show action buttons for recommended dishes
            all_dishes = []
            for lang_name, dishes_map in st.session_state.recipes.items():
                all_dishes.extend(list(dishes_map.keys()))
            matched = []
            low_text = text.lower()
            for dish_name in all_dishes:
                if dish_name.lower() in low_text:
                    matched.append(dish_name)

            # Only extract potential dish names (longer capitalized words or words similar to known dishes)
            common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'please', 'sorry', 'i', 'you', 'me', 'he', 'she', 'it', 'we', 'they', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'message', 'ai', 'right', 'now', 'later', 'try', 'again', 'after', 'before', 'during', 'hello', 'there', 'thank', 'thanks', 'great', 'good', 'wonderful', 'perfect', 'here', 'let', 'place', 'put', 'bring', 'cover', 'remove', 'serve', 'use', 'cook', 'cooking', 'heat', 'boil', 'simmer', 'rest', 'fluff', 'rinse', 'combine', 'reduce', 'lift', 'resist', 'once', 'for', 'this', 'that', 'these', 'those', 'tips', 'success', 'note', 'always', 'want', 'stew', 'stir', 'fry', 'key', 'matters', 'pot', 'rice'}
            mentioned = set()
            words = [w.strip('.,;:!()[]"\'') for w in text.split()] if text else []
            for w in words:
                if w and w[0].isupper() and len(w) > 2 and w.lower() not in common_words:
                    mentioned.add(w)

            unknowns = []
            for candidate in mentioned:
                if candidate not in all_dishes and candidate.lower() not in (d.lower() for d in all_dishes):
                    unknowns.append(candidate)

            for md_idx, md in enumerate(matched):
                md_safe = md.replace(" ", "_")
                kopen = f'open_msg_{i}_{md_safe}_{md_idx}_{_make_stable_key(md)}'
                kadd = f'add_msg_{i}_{md_safe}_{md_idx}_{_make_stable_key(md)}'
                ca, cb = st.columns([3, 1])
                if ca.button(f'View recipe: {md}', key=kopen):
                    st.session_state.dish = md
                    st.session_state.page = 'steps'
                if cb.button('Add to order', key=kadd):
                    st.session_state.orders.append(md)
                    st.success(f'Added {md} to order')

            for unk_idx, unk in enumerate(unknowns):
                cu, cv = st.columns([4, 1])
                cu.markdown(f"**Suggested (not in menu):** {unk}")
                if cv.button(f'Add {unk} to menu', key=f'add_unknown_{i}_{unk_idx}_{_make_stable_key(unk)}'):
                    prompt_gen = (
                        f"You are a professional recipe writer and teacher. Produce a single JSON object only (no extra surrounding text) describing the dish '{unk}'. "
                        "The JSON object must include these fields:\n"
                        "- name: string\n"
                        "- servings: string or null\n"
                        "- prep_time: string or null\n"
                        "- cook_time: string or null\n"
                        "- ingredients: array of short strings\n"
                        "- steps: array of short step strings (ordered)\n"
                        "- tips: array of short teaching tips (optional)\n"
                        "- safety: array of short safety notes (optional)\n"
                        "Return only valid JSON. Keep all text concise and suitable for a beginner cook."
                    )
                    with st.spinner(f'Asking AI to generate recipe for {unk}...'):
                        try:
                            gen_resp = generate_text(prompt_gen, model='gemini-2.5-flash')
                        except Exception as e:
                            st.error(f'Failed to generate recipe: {e}')
                            gen_resp = ''

                    if gen_resp:
                        parsed = None
                        try:
                            parsed = json.loads(gen_resp)
                        except Exception:
                            m = re.search(r"\{.*\}", gen_resp, flags=re.S)
                            if m:
                                try:
                                    parsed = json.loads(m.group(0))
                                except Exception:
                                    parsed = None

                        steps = []
                        to_store = None
                        if isinstance(parsed, dict) and parsed.get('steps'):
                            to_store = parsed
                            steps = [s.strip() for s in parsed.get('steps') if s and s.strip()]
                        else:
                            for line in gen_resp.splitlines():
                                line = line.strip()
                                line = re.sub(r'^[0-9]+[\.)\s]+', '', line)
                                if line:
                                    steps.append(line)
                            if steps:
                                to_store = {'name': unk, 'servings': None, 'prep_time': None, 'cook_time': None, 'ingredients': [], 'steps': steps}

                        if to_store is None:
                            st.error('AI returned no usable recipe. See raw output.')
                            with st.expander('Raw AI output', expanded=True):
                                st.text(gen_resp)
                        else:
                            if language not in st.session_state.recipes:
                                st.session_state.recipes[language] = {}
                            st.session_state.recipes[language][unk] = to_store
                            st.success(f'Added {unk} to menu ({language})')
                            st.session_state.dish = unk
                            st.session_state.page = 'steps'

    # Chat input
    st.session_state.chat_input = st.text_area('Message', value=st.session_state.chat_input, key='chat_input_box_bottom', height=120)
    if st.button('Send', key='chat_send_bottom'):
        user_text = st.session_state.chat_input.strip()
        if user_text:
            st.session_state.chat_messages.append({'role': 'user', 'text': user_text})
            st.session_state.chat_input = ''

            avail = []
            avail_src = st.session_state.recipes if 'recipes' in st.session_state else RECIPES
            for lang_name, dishes_map in avail_src.items():
                avail.append(f"{lang_name}: {', '.join(sorted(dishes_map.keys()))}")
            avail_text = '\n'.join(avail)

            prompt = (
                "You are StepCook, an assistant that teaches cooking clearly and safely. "
                "When providing recipes or tips, organize your response for a beginner cook: first a short Ingredients list, then approximate Prep and Cook times (if known), then concise, numbered step-by-step instructions, and finish with 2–3 short practical tips and one brief safety note. "
                "Keep language simple and actionable. When suggesting alternative dishes, provide 1–2 short recommendations and a brief reason.\n\n"
                "User message: \n" + user_text + "\n\n"
                "Available dishes and recipes (by language):\n" + avail_text + "\n\n"
                "Answer as a friendly cooking teacher: organized sections, clear steps, and short tips."
            )

            with st.spinner('StepCook is thinking...'):
                try:
                    ai_response = generate_text(prompt, model='gemini-2.5-flash')
                except Exception as e:
                    ai_response = f"ERROR: {e}"

            raw = ai_response
            err_indicators = ['ERROR calling Google GenAI:', 'Traceback', 'RESOURCE_EXHAUSTED', 'Quota', 'API key not valid']
            looks_like_error = any(ind in raw for ind in err_indicators)
            if looks_like_error:
                recipe_candidate = None
                m = re.search(r"i want (?:a |an |the )?([A-Za-z ]+)", user_text, flags=re.I)
                if not m:
                    m = re.search(r"make (?:a |an |the )?([A-Za-z ]+)", user_text, flags=re.I)
                if not m:
                    toks = [t.strip('.,!?') for t in user_text.split() if t.strip()] if user_text else []
                    if toks:
                        recipe_candidate = toks[-1].title()
                else:
                    recipe_candidate = m.group(1).strip().title()

                local_recipe = None
                avail_src = st.session_state.recipes if 'recipes' in st.session_state else RECIPES
                all_dishes = []
                for lang_name, dishes_map in avail_src.items():
                    all_dishes.extend(list(dishes_map.keys()))

                if recipe_candidate:
                    close = difflib.get_close_matches(recipe_candidate, all_dishes, n=1, cutoff=0.6)
                    if close:
                        match = close[0]
                        if 'recipes' not in st.session_state:
                            st.session_state.recipes = {lang: dict(dmap) for lang, dmap in RECIPES.items()}
                        st.session_state.chat_messages.append({'role': 'assistant', 'text': f"I couldn't reach the AI, but I can open a similar recipe I have: {match}"})
                        st.session_state.dish = match
                        st.session_state.page = 'steps'
                        if any(ind in raw for ind in err_indicators):
                            st.session_state.last_ai_error = raw
                        else:
                            st.session_state.last_ai_error = None
                    else:
                        template_keys = ['pizza', 'pasta', 'omelette', 'egg', 'fish']
                        tmatch = difflib.get_close_matches(recipe_candidate.lower(), template_keys, n=1, cutoff=0.6)
                        if tmatch:
                            local_recipe = _local_recipe_template(tmatch[0])
                        else:
                            local_recipe = _local_recipe_template(recipe_candidate)

                if local_recipe:
                    if 'recipes' not in st.session_state:
                        st.session_state.recipes = {lang: dict(dmap) for lang, dmap in RECIPES.items()}
                    lang = st.session_state.get('language', list(st.session_state.recipes.keys())[0])
                    if lang not in st.session_state.recipes:
                        st.session_state.recipes[lang] = {}
                    st.session_state.recipes[lang][local_recipe['name']] = local_recipe
                    st.session_state.chat_messages.append({'role': 'assistant', 'text': f"I couldn't reach the AI, but I can provide a quick {local_recipe['name']} recipe:"})
                    st.session_state.dish = local_recipe['name']
                    st.session_state.page = 'steps'
                    if any(ind in raw for ind in err_indicators):
                        st.session_state.last_ai_error = raw
                    else:
                        st.session_state.last_ai_error = None
                else:
                    st.session_state.chat_messages.append({'role': 'assistant', 'text': 'Sorry — I could not reach the AI right now. Please try again later.'})
                    if any(ind in raw for ind in err_indicators):
                        st.session_state.last_ai_error = raw
                    else:
                        st.session_state.last_ai_error = None
            else:
                st.session_state.chat_messages.append({'role': 'assistant', 'text': raw})
                st.session_state.last_ai_error = None


def steps_view(st):
    """Render the recipe steps view."""
    dish = st.session_state.dish
    language = st.session_state.language
    if dish is None:
        st.warning('No dish selected.')
        return
    st.markdown(f"### 👨‍🍳 {dish} ({language})")
    src = st.session_state.recipes if 'recipes' in st.session_state else RECIPES
    dish_entry = src.get(language, {}).get(dish)
    if isinstance(dish_entry, dict):
        steps = dish_entry.get('steps', [])
        ingredients = dish_entry.get('ingredients', [])
        prep_time = dish_entry.get('prep_time')
        cook_time = dish_entry.get('cook_time')
        tips = dish_entry.get('tips', []) or []
        safety = dish_entry.get('safety', []) or []
    else:
        steps = dish_entry or []
        ingredients = []
        prep_time = None
        cook_time = None
        tips = []
        safety = []

    # Learning mode selector
    mode = st.selectbox("📚 Learning Mode", ["Standard", "Beginner", "Expert", "Safety-First"])

    if mode == "Beginner":
        st.info("👶 Beginner Mode: Take your time, read all safety notes, and don't rush the process.")
    elif mode == "Expert":
        st.info("👨‍🍳 Expert Mode: Focus on technique refinement and flavor optimization.")
    elif mode == "Safety-First":
        st.warning("⚠️ Safety-First Mode: Pay extra attention to safety notes and temperature guidelines.")

    # Navigation buttons
    bcol1, bcol2 = st.columns([1, 2])
    if bcol1.button('🔙 Back to Menu', key='back_to_menu'):
        st.session_state.page = 'menu'
        if 'current_step' in st.session_state:
            st.session_state.current_step = 0
    ask_ai = bcol2.button('🤖 Ask StepCook Assistant', key='ask_ai_btn')

    # Cooking timer
    if any("minute" in step.lower() or "hour" in step.lower() or "second" in step.lower() for step in steps):
        st.markdown("### ⏰ Cooking Timer")
        col1, col2 = st.columns(2)
        with col1:
            cook_minutes = st.number_input("Minutes", min_value=0, max_value=120, value=0)
        with col2:
            cook_seconds = st.number_input("Seconds", min_value=0, max_value=59, value=0)

        if st.button("⏰ Start Timer"):
            import time
            total_seconds = cook_minutes * 60 + cook_seconds
            if total_seconds > 0:
                timer_placeholder = st.empty()
                for i in range(total_seconds, 0, -1):
                    mins, secs = divmod(i, 60)
                    timer_placeholder.metric("Timer", f"{mins:02d}:{secs:02d}")
                    time.sleep(1)
                timer_placeholder.success("⏰ Time's up! Check your dish.")
            else:
                st.warning("Please set a duration greater than 0")

    # Ingredients section
    if ingredients:
        st.markdown("**Ingredients**")
        for ing in ingredients:
            st.markdown(f"- {ing}")

        if st.button("📝 Add to Shopping List"):
            for ing in ingredients:
                if ing not in st.session_state.shopping_list:
                    st.session_state.shopping_list.append(ing)
            st.success(f"Added {len(ingredients)} ingredients to your shopping list!")

        if st.session_state.shopping_list:
            with st.expander(f"🛒 Your Shopping List ({len(st.session_state.shopping_list)} items)", expanded=False):
                for idx, item in enumerate(st.session_state.shopping_list):
                    col1, col2 = st.columns([4, 1])
                    col1.write(f"- {item}")
                    if col2.button("❌", key=f"remove_item_{idx}"):
                        st.session_state.shopping_list.remove(item)
                        st.rerun()

    if prep_time or cook_time:
        parts = []
        if prep_time:
            parts.append(f"Prep: {prep_time}")
        if cook_time:
            parts.append(f"Cook: {cook_time}")
        st.markdown("**Times:** " + ", ".join(parts))

    # Progress tracker
    if 'current_step' not in st.session_state:
        st.session_state.current_step = 0

    total_steps = len(steps)

    st.markdown(f"### Progress: Step {st.session_state.current_step + 1} of {total_steps}")
    progress_pct = (st.session_state.current_step + 1) / total_steps if total_steps > 0 else 0
    st.progress(progress_pct)

    # Step navigation
    nav_cols = st.columns([1, 1, 1])
    with nav_cols[0]:
        if st.button('◀ Previous Step', disabled=st.session_state.current_step <= 0):
            st.session_state.current_step = max(0, st.session_state.current_step - 1)
    with nav_cols[1]:
        if st.button('Next Step', disabled=st.session_state.current_step >= total_steps - 1):
            st.session_state.current_step = min(total_steps - 1, st.session_state.current_step + 1)
    with nav_cols[2]:
        if st.button('Reset Progress'):
            st.session_state.current_step = 0

    # Render current step
    current_step_idx = st.session_state.current_step
    if current_step_idx < len(steps):
        st.markdown(f"<div class='step-row active-step'> <div class='step-index' style='background-color:#e53e3e;'>{current_step_idx+1}</div> <div class='step-text'>{steps[current_step_idx]}</div> </div>", unsafe_allow_html=True)

    # Show all steps option
    if st.checkbox("Show All Steps", value=False):
        st.markdown("<div class='steps-container'>", unsafe_allow_html=True)
        for i, s in enumerate(steps):
            if i == current_step_idx:
                st.markdown(f"<div class='step-row active-step'> <div class='step-index' style='background-color:#e53e3e;'>{i+1}</div> <div class='step-text'>{s}</div> </div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='step-row'> <div class='step-index'>{i+1}</div> <div class='step-text'>{s}</div> </div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Tips and safety notes
    if tips or safety:
        with st.expander('🎓 Detailed Teaching Notes and Safety', expanded=False):
            st.markdown("### 🔥 Kitchen Safety Guidelines")
            st.markdown("""
            - **Always wash hands** before cooking and after touching raw meat/poultry
            - **Keep knives sharp** - dull knives are more dangerous than sharp ones
            - **Never leave cooking food unattended**, especially when using oil or high heat
            - **Use proper ventilation** - turn on exhaust fans when cooking
            - **Clean spills immediately** to prevent slips and falls
            - **Keep a fire extinguisher nearby** - never pour water on a grease fire
            - **Check expiration dates** - discard expired ingredients
            """)

            if tips:
                st.markdown("### 💡 Expert Tips")
                for t in tips:
                    st.markdown(f"- {t}")

            if safety:
                st.markdown("### ⚠️ Specific Dish Safety")
                for sft in safety:
                    st.markdown(f"- {sft}")

            equipment_notes = []
            dish_lower = dish.lower()
            if any(item in dish_lower for item in ['oven', 'bake', 'roast']):
                equipment_notes.append("🔥 Preheat oven properly before placing food inside")
                equipment_notes.append("🧤 Use oven mitts when handling hot pans/dishes")
            if any(item in dish_lower for item in ['fry', 'oil', 'deep', 'pan']):
                equipment_notes.append("🌡️ Monitor oil temperature carefully to prevent overheating")
                equipment_notes.append("💦 Keep water away from hot oil to prevent splattering")
            if any(item in dish_lower for item in ['knife', 'cut', 'chop', 'dice']):
                equipment_notes.append("🔪 Always use proper cutting technique to avoid injury")

            if equipment_notes:
                st.markdown("### 🛠️ Equipment Safety")
                for note in equipment_notes:
                    st.markdown(f"- {note}")

    if ask_ai:
        prompt = f"Provide concise tips, safety notes, and one short variation for preparing {dish}.\nSteps:\n"
        for i, s in enumerate(steps, 1):
            prompt += f"{i}. {s}\n"

        with st.spinner('Contacting StepCook Assistant...'):
            res = generate_text(prompt, model='gemini-2.5-flash')

        if res.startswith('ERROR'):
            st.error('AI request failed. Expand for diagnostics.')
            with st.expander('Diagnostics / raw output', expanded=True):
                st.code(res)
        else:
            st.success('StepCook Assistant response')
            with st.expander('StepCook Response', expanded=True):
                try:
                    st.markdown(res)
                except Exception:
                    st.text_area('Response', value=res, height=300)
                st.download_button('Download response', res, file_name=f"StepCook_response_{dish.replace(' ', '_')}.txt")

    # Completion tracking
    if st.session_state.current_step == len(steps) - 1:
        if dish not in st.session_state.completed_recipes:
            if st.button("✅ Mark Recipe as Completed", key="mark_completed"):
                st.session_state.completed_recipes.append(dish)
                st.session_state.cooking_hours += 1
                st.balloons()
                st.success(f"🎉 Congratulations! You've completed {dish} and earned a cooking achievement!")
        else:
            st.success(f"✅ You've already completed {dish}")

    # Achievement summary
    with st.expander("🏆 Your Cooking Achievements", expanded=False):
        st.write(f"**Completed Recipes:** {len(st.session_state.completed_recipes)}")
        st.write(f"**Estimated Cooking Hours:** {st.session_state.cooking_hours}")
        if st.session_state.completed_recipes:
            st.write("**Recipes Completed:**")
            for completed in st.session_state.completed_recipes:
                st.write(f"- {completed}")

        if len(st.session_state.completed_recipes) >= 5:
            st.write("🏅 **Chef Apprentice**: Completed 5+ recipes!")
        if len(st.session_state.completed_recipes) >= 10:
            st.write("🎖️ **Sous Chef**: Completed 10+ recipes!")
        if len(st.session_state.completed_recipes) >= 15:
            st.write("👑 **Head Chef**: Completed 15+ recipes!")
