const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";

// Fired on window whenever the stored login changes (login, logout, expired token),
// so the navbar and open pages can update without a reload.
export const AUTH_EVENT = "algoset:auth-changed";

function notifyAuthChanged() {
  if (typeof window !== "undefined") window.dispatchEvent(new Event(AUTH_EVENT));
}

export function hasStoredLogin() {
  return typeof window !== "undefined" && !!localStorage.getItem("access_token");
}

export function clearStoredLogin() {
  if (typeof window === "undefined") return;
  const had = !!localStorage.getItem("access_token");
  localStorage.removeItem("access_token");
  localStorage.removeItem("refresh_token");
  if (had) notifyAuthChanged();
}

function getAuthHeaders() {
  const token = typeof window !== "undefined" ? localStorage.getItem("access_token") : null;
  return {
    "Content-Type": "application/json",
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  };
}

// The access token lasts a day; the refresh token keeps the person signed in for a week.
let refreshing = null;
function refreshAccessToken() {
  const refresh = typeof window !== "undefined" ? localStorage.getItem("refresh_token") : null;
  if (!refresh) return Promise.resolve(false);
  refreshing ||= fetch(`${API_BASE}/auth/refresh/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh }),
  })
    .then(async (res) => {
      if (!res.ok) return false;
      const data = await res.json();
      // Signed out while we were waiting: stay signed out.
      if (localStorage.getItem("refresh_token") !== refresh) return false;
      localStorage.setItem("access_token", data.access);
      return true;
    })
    .catch(() => false)
    .finally(() => { refreshing = null; });
  return refreshing;
}

async function request(endpoint, options = {}) {
  const url = `${API_BASE}${endpoint.startsWith("/") ? endpoint : `/${endpoint}`}`;
  try {
    const send = () => fetch(url, {
      ...options,
      headers: {
        ...getAuthHeaders(),
        ...options.headers,
      },
    });
    const sentLogin = hasStoredLogin();
    let res = await send();

    if (res.status === 401 && sentLogin && (await refreshAccessToken())) res = await send();

    if (res.status === 401) {
      clearStoredLogin();
      // An expired or invalid saved login makes the API reject even public pages.
      // The request was refused before doing anything, so retry it signed out;
      // pages that really need an account then get a clean "sign in" 401.
      if (sentLogin) res = await send();
    }

    if (!res.ok) {
      let errData = {};
      try {
        errData = await res.json();
      } catch {
        errData = { detail: res.statusText };
      }

      let errorMsg = "";
      if (typeof errData === "string") {
        errorMsg = errData;
      } else if (errData && typeof errData === "object") {
        if (errData.detail) {
          errorMsg = errData.detail;
        } else if (errData.message) {
          errorMsg = errData.message;
        } else if (errData.non_field_errors) {
          errorMsg = Array.isArray(errData.non_field_errors)
            ? errData.non_field_errors.join(", ")
            : String(errData.non_field_errors);
        } else {
          const fieldErrors = [];
          for (const [field, val] of Object.entries(errData)) {
            const fieldText = Array.isArray(val) ? val.join(", ") : String(val);
            fieldErrors.push(fieldText);
          }
          if (fieldErrors.length > 0) {
            errorMsg = fieldErrors.join(" ");
          }
        }
      }

      const error = new Error(errorMsg || `So'rov bajarilmadi (status: ${res.status})`);
      error.status = res.status;
      error.data = errData;
      throw error;
    }

    if (res.status === 204) return null;
    return await res.json();
  } catch (error) {
    throw error;
  }
}

export const api = {
  // ---------------------------------------------------------------- learning path
  async getTracks() {
    return await request("/learn/tracks/");
  },

  async getTrack(slug) {
    return await request(`/learn/tracks/${slug}/`);
  },

  async getCourseLesson(slug) {
    return await request(`/learn/lessons/${slug}/`);
  },

  async markLessonRead(slug) {
    return await request(`/learn/lessons/${slug}/read/`, { method: "POST" });
  },

  async getMyPoints() {
    return await request("/learn/me/points/");
  },

  // ---------------------------------------------------------------- external platforms
  async getLinkedAccounts() {
    return await request("/integrations/accounts/");
  },

  async linkAccount(platform, handle) {
    return await request("/integrations/accounts/", { method: "POST", body: JSON.stringify({ platform, handle }) });
  },

  async verifyAccount(platform) {
    return await request(`/integrations/accounts/${platform}/verify/`, { method: "POST" });
  },

  async syncAccount(platform) {
    return await request(`/integrations/accounts/${platform}/sync/`, { method: "POST" });
  },

  async unlinkAccount(platform) {
    return await request(`/integrations/accounts/${platform}/`, { method: "DELETE" });
  },

  async checkExternalProblem(id) {
    return await request(`/integrations/problems/${id}/check/`, { method: "POST" });
  },

  async getMyRating() {
    return await request("/integrations/ratings/me/");
  },

  async getLeaderboard() {
    return await request("/integrations/ratings/leaderboard/");
  },

  async getUpcomingContests(platform = "") {
    return await request(`/integrations/contests/upcoming/${platform ? `?platform=${platform}` : ""}`);
  },

  // ---------------------------------------------------------------- notifications
  async getNotificationPrefs() {
    return await request("/notifications/preferences/");
  },

  async updateNotificationPrefs(data) {
    return await request("/notifications/preferences/", { method: "PATCH", body: JSON.stringify(data) });
  },

  async linkTelegram() {
    return await request("/notifications/telegram/", { method: "POST" });
  },

  async unlinkTelegram() {
    return await request("/notifications/telegram/", { method: "DELETE" });
  },

  async getStats() {
    return await request("/stats/");
  },

  async recordVisit(visitor) {
    return await request("/stats/visit/", { method: "POST", body: JSON.stringify({ visitor }) });
  },

  async getCatalog(params = {}) {
    const query = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== "" && v != null));
    return await request(`/integrations/catalog/?${query}`);
  },

  async getCategories() {
    try {
      return await request("/categories/");
    } catch {
      return [];
    }
  },

  async getTopics() {
    try {
      return await request("/topics/");
    } catch {
      return [];
    }
  },

  async toggleTopicComplete(slug) {
    return await request(`/topics/${slug}/complete/`, { method: "POST" });
  },

  async getProblemTags() {
    try {
      return await request("/problems/tags/");
    } catch {
      return [];
    }
  },

  async getProblems(params = {}) {
    const query = new URLSearchParams(params).toString();
    try {
      return await request(`/problems/${query ? `?${query}` : ""}`);
    } catch {
      return { count: 0, results: [] };
    }
  },

  // Every visible problem in course order, lesson problems included (throws on failure).
  async getProblemCatalog() {
    const data = await request("/problems/?page_size=500");
    return Array.isArray(data) ? data : data?.results || [];
  },

  async getProblem(slug) {
    return await request(`/problems/${slug}/`);
  },

  async getProblemNeighbors(slug, lesson) {
    return await request(`/problems/${slug}/neighbors/${lesson ? `?lesson=${encodeURIComponent(lesson)}` : ""}`);
  },

  async runCode(slug, code, customInput, language = "python3") {
    return await request(`/problems/${slug}/run/`, {
      method: "POST",
      body: JSON.stringify({ code, custom_input: customInput, language }),
    });
  },

  async submitCode(slug, code, contestId = null, language = "python3") {
    return await request(`/problems/${slug}/submit/`, {
      method: "POST",
      body: JSON.stringify({ code, contest_id: contestId, language }),
    });
  },

  async getProblemSubmissions(slug) {
    try {
      return await request(`/problems/${slug}/submissions/`);
    } catch {
      return [];
    }
  },

  async getProblemDiscussions(slug) {
    try {
      return await request(`/problems/${slug}/discussions/`);
    } catch {
      return [];
    }
  },

  async createDiscussion(slug, title, content) {
    return await request(`/problems/${slug}/discussions/`, {
      method: "POST",
      body: JSON.stringify({ title, content }),
    });
  },

  async addDiscussionComment(slug, discId, content) {
    return await request(`/problems/${slug}/discussions/${discId}/comments/`, {
      method: "POST",
      body: JSON.stringify({ content }),
    });
  },

  async getContests(status = "all") {
    try {
      const sp = new URLSearchParams();
      if (status && status !== "all") {
        sp.set("status", status);
      } else if (status === "all") {
        sp.set("status", "all");
      }
      sp.set("page_size", "250");
      const qs = sp.toString();
      const res = await request(`/contests/${qs ? `?${qs}` : ""}`);
      return Array.isArray(res) ? res : (res?.results || []);
    } catch {
      return [];
    }
  },

  async getContestStudioStats() {
    try {
      return await request("/contests/studio_stats/");
    } catch {
      return { total: 0, public: 0, private: 0, draft: 0, pending: 0, rejected: 0, upcoming: 0, ongoing: 0, past: 0 };
    }
  },

  async getContest(slug) {
    return await request(`/contests/${slug}/`);
  },

  async joinContest(slug) {
    return await request(`/contests/${slug}/join/`, { method: "POST" });
  },

  async getMe() {
    return await request("/auth/me/");
  },

  async login(username, password) {
    const data = await request("/auth/login/", {
      method: "POST",
      body: JSON.stringify({ username, password }),
    });
    if (typeof window !== "undefined" && data.access) {
      localStorage.setItem("access_token", data.access);
      if (data.refresh) localStorage.setItem("refresh_token", data.refresh);
      notifyAuthChanged();
    }
    return data;
  },

  async getSubmission(id) {
    return await request(`/submissions/${id}/`);
  },

  async getUsers() {
    try {
      const res = await request("/users/");
      return Array.isArray(res) ? res : (res.results || []);
    } catch {
      return [];
    }
  },

  async setUserRole(userId, role) {
    return await request(`/users/${userId}/set_role/`, {
      method: "POST",
      body: JSON.stringify({ role }),
    });
  },

  async verifyUserEmailAdmin(userId) {
    return await request(`/users/${userId}/verify_email/`, {
      method: "POST",
    });
  },

  async verifyEmail(token) {
    return await request("/auth/verify-email/", {
      method: "POST",
      body: JSON.stringify({ token }),
    });
  },

  async requestPasswordReset(email) {
    return await request("/auth/password-reset/", {
      method: "POST",
      body: JSON.stringify({ email }),
    });
  },

  async confirmPasswordReset(uid, token, password) {
    return await request("/auth/password-reset/confirm/", {
      method: "POST",
      body: JSON.stringify({ uid, token, password }),
    });
  },

  async resendVerification(email) {
    return await request("/auth/resend-verification/", {
      method: "POST",
      body: JSON.stringify(email ? { email } : {}),
    });
  },

  async createProblem(data) {
    return await request("/problems/", {
      method: "POST",
      body: JSON.stringify(data),
    });
  },

  async requestProblemPublic(slug) {
    return await request(`/problems/${slug}/request_public/`, {
      method: "POST",
    });
  },

  async reviewProblem(slug, decision, feedback = "") {
    return await request(`/problems/${slug}/review_request/`, {
      method: "POST",
      body: JSON.stringify({ decision, feedback }),
    });
  },

  async getPendingProblems() {
    try {
      return await request("/problems/pending/");
    } catch {
      return [];
    }
  },

  async getPublicationRequests(status = "", type = "") {
    try {
      const params = new URLSearchParams();
      if (status) params.append("status", status);
      if (type) params.append("type", type);
      const query = params.toString() ? `?${params.toString()}` : "";
      return await request(`/publication-requests/${query}`);
    } catch {
      return [];
    }
  },

  async createContest(data) {
    return await request("/contests/", {
      method: "POST",
      body: JSON.stringify(data),
    });
  },

  async requestContestPublic(slug) {
    return await request(`/contests/${slug}/request_public/`, {
      method: "POST",
    });
  },

  async reviewContest(slug, decision, feedback = "") {
    return await request(`/contests/${slug}/review_request/`, {
      method: "POST",
      body: JSON.stringify({ decision, feedback }),
    });
  },

  async getPendingContests() {
    try {
      return await request("/contests/pending/");
    } catch {
      return [];
    }
  },

  async finalizeContestRatings(slug) {
    return await request(`/contests/${slug}/finalize_ratings/`, {
      method: "POST",
      body: JSON.stringify({ force: true }),
    });
  },

  async createCategory(data) {
    return await request("/categories/", {
      method: "POST",
      body: JSON.stringify(data),
    });
  },

  async updateCategory(slug, data) {
    return await request(`/categories/${slug}/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async deleteCategory(slug) {
    return await request(`/categories/${slug}/`, {
      method: "DELETE",
    });
  },

  async createTopic(data) {
    return await request("/topics/", {
      method: "POST",
      body: JSON.stringify(data),
    });
  },

  async updateTopic(slug, data) {
    return await request(`/topics/${slug}/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async deleteTopic(slug) {
    return await request(`/topics/${slug}/`, {
      method: "DELETE",
    });
  },

  async completeTopic(slug) {
    return await request(`/topics/${slug}/complete/`, {
      method: "POST",
    });
  },

  async getLearningStudioStats() {
    try {
      return await request("/categories/studio_stats/");
    } catch {
      return {
        categories_count: 0,
        active_categories_count: 0,
        topics_count: 0,
        lessons_count: 0,
        published_lessons_count: 0,
        private_lessons_count: 0,
        pending_lessons_count: 0,
      };
    }
  },

  async getLessons(params = {}) {
    try {
      const searchParams = new URLSearchParams();
      for (const [k, v] of Object.entries(params)) {
        if (v !== undefined && v !== null && v !== "") {
          searchParams.append(k, v);
        }
      }
      const qs = searchParams.toString();
      const res = await request(`/lessons/${qs ? `?${qs}` : ""}`);
      return Array.isArray(res) ? res : (res.results || []);
    } catch {
      return [];
    }
  },

  async getLesson(slug) {
    return await request(`/lessons/${slug}/`);
  },

  async createLesson(data) {
    return await request("/lessons/", {
      method: "POST",
      body: JSON.stringify(data),
    });
  },

  async updateLesson(slug, data) {
    return await request(`/lessons/${slug}/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async deleteLesson(slug) {
    return await request(`/lessons/${slug}/`, {
      method: "DELETE",
    });
  },

  async requestLessonPublic(slug) {
    return await request(`/lessons/${slug}/request_public/`, {
      method: "POST",
    });
  },

  async reviewLesson(slug, decision, feedback = "") {
    return await request(`/lessons/${slug}/review_request/`, {
      method: "POST",
      body: JSON.stringify({ decision, feedback }),
    });
  },

  async completeLesson(slug) {
    return await request(`/lessons/${slug}/complete/`, {
      method: "POST",
    });
  },

  async updateProblem(slug, data) {
    return await request(`/problems/${slug}/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async deleteProblem(slug) {
    return await request(`/problems/${slug}/`, {
      method: "DELETE",
    });
  },

  async updateContest(slug, data) {
    return await request(`/contests/${slug}/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async deleteContest(slug) {
    return await request(`/contests/${slug}/`, {
      method: "DELETE",
    });
  },

  async updateMe(data) {
    return await request("/auth/me/", {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async register(username, email, password) {
    return await request("/auth/register/", {
      method: "POST",
      body: JSON.stringify({ username, email, password }),
    });
  },

  async getProblemAuthoring(slug) {
    return await request(`/problems/${slug}/authoring/`);
  },

  async updateProblemAuthoring(slug, data) {
    return await request(`/problems/${slug}/authoring/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async generateCodeTemplates(mode, signature) {
    return await request("/problems/generate_templates/", {
      method: "POST",
      body: JSON.stringify({ execution_mode: mode, function_signature: signature }),
    });
  },

  async createProblemVersion(slug) {
    return await request(`/problems/${slug}/create_version/`, {
      method: "POST",
    });
  },

  async updateProblemVersion(slug, versionNum, data) {
    return await request(`/problems/${slug}/versions/${versionNum}/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async getVersionTestcases(slug, versionNum) {
    return await request(`/problems/${slug}/versions/${versionNum}/testcases/`);
  },

  async addVersionTestcase(slug, versionNum, data) {
    return await request(`/problems/${slug}/versions/${versionNum}/testcases/`, {
      method: "POST",
      body: JSON.stringify(data),
    });
  },

  async updateVersionTestcase(slug, versionNum, caseId, data) {
    return await request(`/problems/${slug}/versions/${versionNum}/testcases/${caseId}/`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  },

  async deleteVersionTestcase(slug, versionNum, caseId) {
    return await request(`/problems/${slug}/versions/${versionNum}/testcases/${caseId}/`, {
      method: "DELETE",
    });
  },

  async uploadTestcasesZip(slug, versionNum, file, isSample = false, groupName = "") {
    const token = typeof window !== "undefined" ? localStorage.getItem("access_token") : null;
    const formData = new FormData();
    formData.append("file", file);
    formData.append("is_sample", isSample);
    if (groupName) formData.append("group_name", groupName);

    const res = await fetch(`${API_BASE}/problems/${slug}/versions/${versionNum}/upload_zip/`, {
      method: "POST",
      headers: {
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      body: formData,
    });
    if (!res.ok) {
      let errorMsg = "";
      try {
        const err = await res.json();
        errorMsg = err.detail || err.message;
      } catch {}
      throw new Error(errorMsg || `ZIP fayl yuklashda xatolik (status: ${res.status})`);
    }
    return await res.json();
  },

  async generateExpectedOutputs(slug, versionNum, referenceSolution = "") {
    return await request(`/problems/${slug}/versions/${versionNum}/generate_outputs/`, {
      method: "POST",
      body: JSON.stringify({ reference_solution: referenceSolution }),
    });
  },

  async validateProblemVersion(slug, versionNum, referenceSolution = "", wrongSolution = "") {
    return await request(`/problems/${slug}/versions/${versionNum}/validate/`, {
      method: "POST",
      body: JSON.stringify({ reference_solution: referenceSolution, wrong_solution: wrongSolution }),
    });
  },

  async getValidationStatus(slug, versionNum) {
    return await request(`/problems/${slug}/versions/${versionNum}/validation_status/`);
  },

  async publishProblemVersion(slug, versionNum) {
    return await request(`/problems/${slug}/versions/${versionNum}/publish/`, {
      method: "POST",
    });
  },
};

