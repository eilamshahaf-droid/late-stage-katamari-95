shader_type canvas_item;
// Lightweight Neo-PS1 screen overlay for GL Compatibility (Android GLES3).
// Adds subtle 4x4 Bayer ordered dithering + faint retro CRT scanlines without
// hurting text readability on portrait phone screens.

uniform sampler2D screen_tex : hint_screen_texture, filter_nearest;
uniform float color_levels : hint_range(8.0, 64.0) = 28.0;
uniform float dither_strength : hint_range(0.0, 1.0) = 0.45;
uniform float scanline_strength : hint_range(0.0, 0.25) = 0.05;
uniform float vignette_strength : hint_range(0.0, 0.5) = 0.14;

float bayer4x4(vec2 pos) {
	int x = int(mod(pos.x, 4.0));
	int y = int(mod(pos.y, 4.0));
	int idx = y * 4 + x;
	if (idx == 0) return 0.0 / 16.0;
	if (idx == 1) return 8.0 / 16.0;
	if (idx == 2) return 2.0 / 16.0;
	if (idx == 3) return 10.0 / 16.0;
	if (idx == 4) return 12.0 / 16.0;
	if (idx == 5) return 4.0 / 16.0;
	if (idx == 6) return 14.0 / 16.0;
	if (idx == 7) return 6.0 / 16.0;
	if (idx == 8) return 3.0 / 16.0;
	if (idx == 9) return 11.0 / 16.0;
	if (idx == 10) return 1.0 / 16.0;
	if (idx == 11) return 9.0 / 16.0;
	if (idx == 12) return 15.0 / 16.0;
	if (idx == 13) return 7.0 / 16.0;
	if (idx == 14) return 13.0 / 16.0;
	return 5.0 / 16.0;
}

void fragment() {
	vec3 col = texture(screen_tex, SCREEN_UV).rgb;

	// Subtle 4x4 Bayer ordered dither into PS1 color depth
	float d = (bayer4x4(floor(FRAGCOORD.xy * 0.5)) - 0.5) / color_levels;
	vec3 quantized = floor((col + d * dither_strength) * color_levels + 0.5) / color_levels;
	col = mix(col, quantized, 0.72);

	// Soft CRT scanline ripple
	float scan = sin(FRAGCOORD.y * 3.14159) * 0.5 + 0.5;
	col *= 1.0 - (scanline_strength * scan);

	// Gentle corner vignette
	vec2 centered = SCREEN_UV * 2.0 - 1.0;
	float vig = clamp(dot(centered, centered) * 0.45, 0.0, 1.0);
	col *= 1.0 - vig * vignette_strength;

	COLOR = vec4(col, 1.0);
}
