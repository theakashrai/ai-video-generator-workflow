// API types matching the backend Pydantic models

export interface VideoGenerationRequest {
  script_prompt: string
  character_type: CharacterType
  voice_style: VoiceStyle
  duration_seconds?: number
  quality?: VideoQuality
  character_config?: CharacterConfig
}

export interface CharacterConfig {
  type: CharacterType
  age_range?: AgeRange
  personality_traits?: PersonalityTrait[]
  visual_style?: VisualStyle
  custom_appearance?: string
}

export interface GenerationTask {
  task_id: string
  request: VideoGenerationRequest
  status: TaskStatus
  current_step?: PipelineStep
  progress_percentage: number
  created_at: string
  started_at?: string
  completed_at?: string
  error_message?: string
  result_path?: string
}

export interface GenerationStatus {
  task_id: string
  status: TaskStatus
  progress_percentage: number
  current_step?: PipelineStep
  estimated_completion?: string
  error_message?: string
}

export interface GenerationResult {
  task_id: string
  video_url: string
  thumbnail_url: string
  metadata: Record<string, any>
  generation_time_seconds: number
}

export interface ModelInfo {
  model_id: string
  name: string
  description: string
  size_gb: number
  category: string
  is_downloaded: boolean
  download_url?: string
}

export interface SystemHealth {
  status: string
  gpu_available: boolean
  gpu_memory_gb: number
  system_memory_gb: number
  disk_space_gb: number
  models_loaded: number
  active_tasks: number
}

export interface ErrorResponse {
  error_code: string
  message: string
  details?: Record<string, any>
  timestamp: string
}

// Enums
export enum CharacterType {
  BABY_HUMAN = 'baby_human',
  BABY_ANIMAL = 'baby_animal',
  ADULT_CELEBRITY = 'adult_celebrity',
  CARTOON_CHARACTER = 'cartoon_character',
}

export enum VoiceStyle {
  BABY_CUTE = 'baby_cute',
  BABY_EXCITED = 'baby_excited',
  BABY_GRUMPY = 'baby_grumpy',
  ADULT_PROFESSIONAL = 'adult_professional',
  ADULT_CASUAL = 'adult_casual',
  CELEBRITY_IMPERSONATION = 'celebrity_impersonation',
}

export enum VideoQuality {
  HD = '720p',
  FHD = '1080p',
  UHD = '4k',
}

export enum TaskStatus {
  QUEUED = 'queued',
  RUNNING = 'running',
  COMPLETED = 'completed',
  FAILED = 'failed',
  CANCELLED = 'cancelled',
}

export enum PipelineStep {
  SCRIPT_GENERATION = 'script_generation',
  AUDIO_SYNTHESIS = 'audio_synthesis',
  IMAGE_GENERATION = 'image_generation',
  LIP_SYNC_ANIMATION = 'lip_sync_animation',
  VIDEO_RENDERING = 'video_rendering',
}

export enum PersonalityTrait {
  ENERGETIC = 'energetic',
  CALM = 'calm',
  SASSY = 'sassy',
  INTELLECTUAL = 'intellectual',
  PLAYFUL = 'playful',
  SERIOUS = 'serious',
}

export enum AgeRange {
  INFANT = '0-2',
  TODDLER = '2-5',
  CHILD = '5-12',
  TEEN = '13-17',
  ADULT = '18+',
}

export enum VisualStyle {
  REALISTIC = 'realistic',
  CARTOON = 'cartoon',
  ANIME = 'anime',
  PIXAR_STYLE = 'pixar_style',
}

// UI-specific types
export interface VideoItem {
  id: string
  title: string
  thumbnail: string
  duration: number
  created_at: string
  status: TaskStatus
  file_size?: number
}

export interface Template {
  id: string
  title: string
  description: string
  character_type: CharacterType
  script_prompt: string
  preview_image?: string
  tags: string[]
}

export interface Theme {
  isDark: boolean
  toggle: () => void
}

// Form types
export interface VideoGenerationFormData {
  script_prompt: string
  character_type: CharacterType
  voice_style: VoiceStyle
  duration_seconds: number
  quality: VideoQuality
  use_custom_character: boolean
  character_config?: CharacterConfig
}

// Utility types
export type ApiResponse<T> = {
  data: T
  error?: ErrorResponse
}

export type PartialExcept<T, K extends keyof T> = Partial<T> & Pick<T, K>