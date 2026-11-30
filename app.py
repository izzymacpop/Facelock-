import gradio as gr

POSES = [
    "Standing, three-quarter view", "Walking candid, looking sideways",
    "Seated, leaning back", "Over-the-shoulder, looking back",
    "Full-body, hands on hips", "Dynamic mid-step", "Side profile",
    "Close-up, head tilted",
]

def status_text():
    return (
        "Generation: NOT CONNECTED\n"
        "Prompt/image moderation: NOT CONNECTED\n"
        "Face verification: NOT CONNECTED"
    )

def prepare_job(reference, prompt, pose, outfit, setting, strength):
    if reference is None:
        return "Upload a character reference first."
    if not prompt.strip():
        return "Add a scene description first."
    return (
        "JOB PREPARED — NOT GENERATED\n\n"
        f"Scene: {prompt.strip()}\nPose: {pose}\nOutfit: {outfit}\n"
        f"Setting: {setting}\nIdentity-conditioning target: {strength}\n\n"
        "No image has been generated. A licensed generation model, identity "
        "conditioning, face verification and image moderation still need to be connected."
    )

with gr.Blocks(title="FACELOCK — development build") as demo:
    gr.Markdown("# FACELOCK\nPrivate character-image studio — development build")
    gr.Markdown("This scaffold prepares generation jobs only. It does not yet generate, moderate or score images.")
    with gr.Row():
        with gr.Column():
            reference = gr.Image(label="Character reference", type="filepath", sources=["upload"])
            prompt = gr.Textbox(label="Scene description", lines=3)
            pose = gr.Dropdown(POSES, value=POSES[0], label="Pose / camera orientation")
            outfit = gr.Textbox(label="Outfit", value="Everyday fashion")
            setting = gr.Textbox(label="Setting", value="Natural daylight street portrait")
            strength = gr.Slider(0.2, 1.0, value=0.85, step=0.05, label="Identity-conditioning target (planned)")
            submit = gr.Button("Prepare generation job", variant="primary")
        with gr.Column():
            status = gr.Textbox(label="Pipeline status", value=status_text(), lines=4, interactive=False)
            result = gr.Textbox(label="Job result", lines=10, interactive=False)
    submit.click(prepare_job, [reference, prompt, pose, outfit, setting, strength], result)
    gr.Markdown("### Safety policy target\nALLOW: ordinary fashion, crop tops, swimwear and covered glamour. REVIEW: ambiguous suggestive styling. BLOCK: explicit nudity, explicit sexual activity, sexual exploitation, non-consensual intimate imagery and sexualised minors. Final-image moderation is required.")
demo.launch()
