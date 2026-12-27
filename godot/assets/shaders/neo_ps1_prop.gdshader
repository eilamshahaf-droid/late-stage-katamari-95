shader_type spatial;
// Neo-PS1 spatial shader: crisp nearest-neighbor textures, cheap per-vertex
// Gouraud lighting (great for mobile GLES3), subtle 15-bit color quantization,
// and ZERO nausea-inducing vertex wobble by default.
render_mode diffuse_lambert, specular_disabled, vertex_lighting;

uniform sampler2D albedo_tex : source_color, filter_nearest, repeat_enable;
uniform vec4 tint_color : source_color = vec4(1.0, 1.0, 1.0, 1.0);
uniform vec2 uv_scale = vec2(1.0, 1.0);
uniform float color_steps : hint_range(8.0, 64.0) = 31.0;
uniform float fog_strength : hint_range(0.0, 1.0) = 0.0;
uniform vec3 fog_color : source_color = vec3(0.11, 0.09, 0.16);
uniform float emission_boost : hint_range(0.0, 1.5) = 0.0;

// Optional classic PS1 snap (0.0 = clean Neo-PS1 with no wobble)
uniform float vertex_snap_strength : hint_range(0.0, 1.0) = 0.0;
uniform vec2 snap_resolution = vec2(240.0, 426.0);

varying float v_cam_dist;

void vertex() {
	UV = UV * uv_scale;
	vec4 view_pos = MODELVIEW_MATRIX * vec4(VERTEX, 1.0);
	v_cam_dist = length(view_pos.xyz);

	if (vertex_snap_strength > 0.001) {
		vec4 clip = PROJECTION_MATRIX * view_pos;
		vec2 ndc = clip.xy / clip.w;
		vec2 snapped = floor(ndc * snap_resolution + 0.5) / snap_resolution;
		clip.xy = mix(ndc, snapped, vertex_snap_strength) * clip.w;
		POSITION = clip;
	}
}

void fragment() {
	vec4 tex = texture(albedo_tex, UV) * tint_color;
	// Subtle PlayStation 1 5-bit per channel quantization
	vec3 col = floor(tex.rgb * color_steps + 0.5) / color_steps;
	if (fog_strength > 0.001) {
		float f = clamp((v_cam_dist - 10.0) / 18.0, 0.0, 1.0) * fog_strength;
		col = mix(col, fog_color, f);
	}
	ALBEDO = col;
	ROUGHNESS = 1.0;
	if (emission_boost > 0.001) {
		EMISSION = col * emission_boost;
	}
}
