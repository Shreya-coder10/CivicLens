import { getAllUsers } from "@/lib/user-store";
import { formatDate } from "@/lib/utils";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Users, Mail, Calendar, ShieldCheck } from "lucide-react";

export const dynamic = "force-dynamic";

export default async function AdminUsersPage() {
  const users = await getAllUsers();

  return (
    <div className="space-y-6">
      <div className="border-b border-slate-200 pb-4">
        <h1 className="text-xl sm:text-2xl font-bold tracking-tight text-slate-900 flex items-center gap-2">
          <Users className="h-6 w-6 text-indigo-700" />
          Citizen &amp; Administrator Account Management ({users.length})
        </h1>
        <p className="text-xs text-slate-600 mt-0.5">
          Registered accounts with role assignments and activity metrics.
        </p>
      </div>

      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {users.map((user) => (
          <Card key={user.id} className="border-slate-200 shadow-sm bg-white hover:border-slate-300 transition-colors">
            <CardHeader className="pb-3">
              <div className="flex items-start justify-between">
                <div className="flex items-center space-x-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-full bg-slate-100 font-bold text-slate-700 text-sm">
                    {user.name.charAt(0).toUpperCase()}
                  </div>
                  <div>
                    <CardTitle className="text-sm font-semibold text-slate-900">
                      {user.name}
                    </CardTitle>
                    <p className="text-xs text-slate-500 font-mono mt-0.5">{user.id}</p>
                  </div>
                </div>
                <Badge variant={user.role === "ADMIN" ? "default" : "teal"}>
                  {user.role}
                </Badge>
              </div>
            </CardHeader>
            <CardContent className="space-y-2 text-xs text-slate-600 pt-0">
              <div className="flex items-center space-x-2">
                <Mail className="h-3.5 w-3.5 text-slate-400" />
                <span className="truncate">{user.email}</span>
              </div>
              <div className="flex items-center space-x-2">
                <Calendar className="h-3.5 w-3.5 text-slate-400" />
                <span>Registered {formatDate(user.created_at || new Date().toISOString())}</span>
              </div>
              <div className="flex items-center justify-between border-t border-slate-100 pt-2 mt-2">
                <span className="text-[11px] font-medium text-slate-500">Filed Issues:</span>
                <span className="font-semibold text-slate-900">
                  {user.complaintsCount || 0} reports
                </span>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
