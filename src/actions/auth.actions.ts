"use server";

import { registerSchema } from "@/lib/validations/auth.schema";
import { registerNewUser } from "@/lib/user-store";

export async function registerUser(formData: {
  name: string;
  email: string;
  password: string;
}) {
  try {
    const validated = registerSchema.safeParse(formData);
    if (!validated.success) {
      return {
        success: false,
        error: validated.error.errors[0]?.message || "Invalid input data",
      };
    }

    const { name, email, password } = validated.data;
    const res = await registerNewUser(name, email, password);

    if (!res.success || !res.user) {
      return {
        success: false,
        error: res.error || "Failed to create account.",
      };
    }

    return {
      success: true,
      user: {
        id: res.user.id,
        name: res.user.name,
        email: res.user.email,
        role: res.user.role,
      },
    };
  } catch (error: any) {
    console.error("Registration error:", error);
    return {
      success: false,
      error: error?.message || "An unexpected error occurred during registration.",
    };
  }
}
