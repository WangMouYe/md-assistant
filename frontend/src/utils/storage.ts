/**
 * 本地存储工具类
 * 提供 Token、用户信息、编辑器内容等数据的本地存储功能
 */

const STORAGE_KEYS = {
  TOKEN: 'token',
  USER: 'user',
  EDITOR_CONTENT: 'editor_content_',
  THEME: 'theme',
} as const

export class Storage {
  /**
   * Token 相关
   */
  static getToken(): string | null {
    return localStorage.getItem(STORAGE_KEYS.TOKEN)
  }

  static setToken(token: string): void {
    localStorage.setItem(STORAGE_KEYS.TOKEN, token)
  }

  static removeToken(): void {
    localStorage.removeItem(STORAGE_KEYS.TOKEN)
  }

  /**
   * 用户信息相关
   */
  static getUser<T = any>(): T | null {
    const userStr = localStorage.getItem(STORAGE_KEYS.USER)
    if (!userStr) return null
    try {
      return JSON.parse(userStr) as T
    } catch {
      return null
    }
  }

  static setUser<T = any>(user: T): void {
    localStorage.setItem(STORAGE_KEYS.USER, JSON.stringify(user))
  }

  static removeUser(): void {
    localStorage.removeItem(STORAGE_KEYS.USER)
  }

  /**
   * 编辑器内容自动保存（防丢失）
   */
  static getEditorContent(documentId: string): string | null {
    return localStorage.getItem(`${STORAGE_KEYS.EDITOR_CONTENT}${documentId}`)
  }

  static setEditorContent(documentId: string, content: string): void {
    localStorage.setItem(`${STORAGE_KEYS.EDITOR_CONTENT}${documentId}`, content)
  }

  static removeEditorContent(documentId: string): void {
    localStorage.removeItem(`${STORAGE_KEYS.EDITOR_CONTENT}${documentId}`)
  }

  /**
   * 主题设置
   */
  static getTheme(): 'light' | 'dark' | null {
    return localStorage.getItem(STORAGE_KEYS.THEME) as 'light' | 'dark' | null
  }

  static setTheme(theme: 'light' | 'dark'): void {
    localStorage.setItem(STORAGE_KEYS.THEME, theme)
  }

  /**
   * 清除所有存储
   */
  static clearAll(): void {
    localStorage.clear()
  }
}

export default Storage
