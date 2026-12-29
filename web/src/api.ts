import type {
  AttemptReview,
  AttemptSummary,
  ContactRequest,
  Exam,
  ExamListItem,
  ExamWithKey,
  ExamStats,
  FeedbackRequest,
  GuestSubmitRequest,
  PhotoJob,
  PhotoJobRequest,
  Profile,
  SubmitAttemptRequest,
} from "../../shared/types";
import { getAccessToken } from "./auth";
import type { AdminSummary, ItemStat } from "../../api/src/admin";
import type { ContactRecord, FeedbackRecord as AdminFeedback } from "../../api/src/repo";

export class ApiError extends Error {
  constructor(public status: number, message: string) {
    super(message);
  }
}

async function call<T>(method: string, path: string, body?: unknown): Promise<T> {
  const token = await getAccessToken();
  const r = await fetch(`/api${path}`, {
    method,
    headers: {
      ...(body ? { "content-type": "application/json" } : {}),
      ...(token ? { authorization: `Bearer ${token}` } : {}),
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new ApiError(r.status, j.message ?? `エラー (${r.status})`);
  return j as T;
}

export const api = {
  exams: () => call<ExamListItem[]>("GET", "/exams"),
  exam: (id: string) => call<Exam>("GET", `/exams/${id}`),
  stats: (id: string) => call<ExamStats>("GET", `/exams/${id}/stats`),
  submit: (req: SubmitAttemptRequest) => call<{ attemptId: string }>("POST", "/attempts", req),
  attempts: () => call<AttemptSummary[]>("GET", "/attempts"),
  attempt: (id: string) => call<AttemptReview>("GET", `/attempts/${id}`),
  me: () => call<Profile>("GET", "/me"),
  saveMe: (p: Profile) => call<Profile>("PUT", "/me", p),
  deleteMe: () => call<{ ok: true }>("DELETE", "/me"),
  /** 提出せずに解答・解説を受け取る（紙で自己採点する人向け。以後の受験は偏差値の母集団に入らない） */
  answerKey: (examId: string, clientId: string, loggedIn: boolean) =>
    call<ExamWithKey>("POST", loggedIn ? "/answer-key" : "/guest/answer-key", { examId, clientId }),
  guestSubmit: (req: GuestSubmitRequest) => call<AttemptReview>("POST", "/guest/attempts", req),
  feedback: (req: FeedbackRequest) => call<{ ok: true }>("POST", "/feedback", req),
  contact: (req: ContactRequest) => call<{ ok: true }>("POST", "/contact", req),
  photoJob: (req: PhotoJobRequest) => call<PhotoJob>("POST", "/photo-jobs", req),
  photoJobStatus: (id: string) => call<PhotoJob>("GET", `/photo-jobs/${id}`),
  adminSummary: () => call<AdminSummary>("GET", "/admin/summary"),
  adminFeedback: () => call<AdminFeedback[]>("GET", "/admin/feedback"),
  adminContacts: () => call<ContactRecord[]>("GET", "/admin/contacts"),
  adminItems: (examId: string) => call<ItemStat[]>("GET", `/admin/exams/${examId}/items`),
};
