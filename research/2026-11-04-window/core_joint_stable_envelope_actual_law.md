# An actual full-stable sign law for the Galilean joint envelope

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: JSE. Status: auxiliary actual-law construction candidate;
independent audit requested. No overlap theorem is asserted.

Inputs read: KJS, kinetic_joint_supconvolution_20261025.md; NCI, SCL,
NET, NSE; MRP's retained-control compactness mechanism. KJS supplies
the exact Galilean contact geometry. The new statement combines it
with an enlarged sign row, retaining both full native curvature and
the nonnegative receiving-envelope gap on one actual law.

The Galilean joint envelope keeps the physical identity \(X'=V\).
This is stronger in that respect than the Brownian-center NSE law,
whose physical velocity is an active input winner.

## JSE1. Confined native family and joint envelope

Work on the fixed horizon \([0,1]\). Let
\[
F_{n,i}=(2i-1)W_n-K\alpha\Psi,\qquad
M_{n,i}(t)=\sup_{y,v}F_{n,i}(t,y,v),\qquad i=0,1,
\]
with the SCL confinement. Along the slow native diagonal,
\[
M_{n,i}(t)\ge i-C\alpha,\qquad
\sup_t[M_{n,i}(t)-M_{n,i}(0)]\le C\alpha,
\qquad |(T+L_{k_n})F_{n,i}|\le C\alpha.
\tag{JSE1}
\]
The bounds hold on valid sources and retain literal original far
receivers.

Fix \(A,B>0\). They may depend on the fixed alpha, but are held fixed
through the native realization limit. Define
\[
G_i(t,x,c)=\sup_{y,v}\left[
F_i(t,y,v)
-A|x-y-t(c-v)|^2-B|c-v|^2\right].
\tag{JSE2}
\]
At an active input pair write
\[
\eta=x-y-t(c-v),\qquad q=c-v,\qquad D=M_i-G_i.
\]
Then
\[
A|\eta|^2+B|q|^2\le D,\qquad M_i-F_i(t,y,v)\le D.
\tag{JSE3}
\]
In particular
\[
|y-x|^2\le2D/A+2D/B,\qquad |v-c|^2\le D/B
\quad (0\le t\le1).
\tag{JSE4}
\]

For the limiting continuous sharp field this is a continuous attained
envelope. A separate finite-native construction below avoids assuming
that a supremum of arbitrary Borel exterior values is automatically
Borel or attained.

## JSE2. Exact transport and receiving inequalities

Move the output from \((t,x,c)\) to \((t+h,x+hc,c)\), and use the
input competitor \((y+hv,v)\). Both penalty terms remain unchanged.
Therefore the lower directional derivative along the OUTPUT kinetic
transport is at least
\[
T_cG_i\ge T_vF_i(t,y,v).
\tag{JSE5}
\]
At a differentiability point this is the familiar KJS equality.
The finite competitor argument suffices along the finite-clock free
flights used below.

For a receiving mark \(w\), shift output \(c\) and input \(v\) by
the SAME \(w\), retaining input \(y\). Again the penalties are unchanged:
\[
\delta_w^2G_i(t,x,c)\ge\delta_w^2F_i(t,y,v).
\tag{JSE6}
\]
Define the nonnegative paired receiving gap
\[
\mathcal E_i(t,x,c;y,v,w)
=\delta_w^2G_i(t,x,c)-\delta_w^2F_i(t,y,v)\ge0.
\tag{JSE7}
\]

Varying only input \(v\) while retaining output and input \(y\)
gives the contact upper curvature
\[
\delta_w^2F_i(t,y,v)
\le2(B+A t^2)|w|^2.
\tag{JSE8}
\]
The global maximum also bounds it by \(2D\).
The joint envelope is semiconvex in output velocity with the same
lower bound \(-2(B+A t^2)I\).

## JSE3. The enlarged sign row pays full curvature and the gap

Put
\[
l=\lambda/2,\qquad u=\Lambda+\lambda/2.
\]
At a selected active input define the even sign row
\[
a_i(w)=
\begin{cases}
u,&\delta_w^2F_i(t,y,v)\ge0,\\
l,&\delta_w^2F_i(t,y,v)<0.
\end{cases}
\tag{JSE9}
\]
For every original row \(k\in[\lambda,\Lambda]\),
\[
\frac12(a_i-k)\delta_w^2F_i
\ge\frac{\lambda}{4}|\delta_w^2F_i|.
\]
Combining JSE5--7 with the native source gives formally
\[
T_cG_i+L_{a_i}G_i
\ge-C\alpha
+\frac{\lambda}{4}\int|\delta_w^2F_i(t,y,v)|\,\nu(dw)
+\frac12\int a_i(w)\mathcal E_i(w)\,\nu(dw).
\tag{JSE10}
\]
The word formally here only postpones the actual-law construction and
the essential-source limit to the next section. The inequality does
not require evaluating the original row on a null-set contact:
its input version follows from the original Pucci upper bound.

For a finite mark annulus \(\rho<|w|<R\), the missing small positive
part costs at most
\[
C(A+B)\rho^{2-\sigma}.
\tag{JSE11}
\]
The missing large positive part costs at most
\(C D R^{-\sigma}\), because every original receiver is below \(M_i\).
Negative omitted parts are favorable. Hence the finite-annulus
version of JSE10 retains its two nonnegative annular work terms,
with these two explicit debts.

## JSE4. Finite-native, finite-clock laws without a Borel-envelope shortcut

Fix first an output source compact. At a fixed alpha, the envelope
input contacts for outputs in this compact lie in another compact,
uniformly over large native \(n\). One local competitor supplies a
lower value, while the global maximum and the positive quadratic
penalties exclude distant inputs.

For each sufficiently large \(n\), choose a compact classical INPUT
domain \(K_n\) inside the native region, exhausting the required
phase space. Its interior contains all the preceding active inputs
and a velocity receiving margin \(R_n\), where \(R_n\to\infty\).
Replace the supremum in JSE2, only at this finite construction stage,
by the maximum over \(K_n\). Denote the continuous envelope by
\(G_{n,i}^{K_n}\). The original global maxima from SCL lie in \(K_n\),
so the same \(M_{n,i}\) is retained.

Choose \(R_n\) small enough relative to the native classical margin
that every selected input and every input receiver with
\(|w|<R_n\) remains in \(K_n\). Thus JSE6 holds for every included
jump. The omitted original Borel tail is handled by its global
maximum-gap bound; it is not substituted into this compact envelope.

Choose \(\rho_n\downarrow0\) with
\((A+B)\rho_n^{2-\sigma}\to0\). On the finite annulus
\(\rho_n<|w|<R_n\), use a measurable active-input selection and the
sign row JSE9. A dominating Poisson proposal measure
\(u\,1_{\{\rho_n<|w|<R_n\}}\nu(dw)dt\) has finite rate. Acceptance
with probability \(a_i/u\) constructs the literal actual process.
Between accepted jumps,
\[
X'=C,\qquad C=\text{constant}.
\tag{JSE12}
\]
There is no feedback ODE in an unknown winning velocity. The active
selection and finite mark kernel are Borel because the finite input
maximum is over a classical compact.

Along each free flight \(G_{n,i}^{K_n}(t,X_t,C_t)\) is locally
Lipschitz in time. Its derivative, whenever it exists, is bounded
below by the native transport derivative at every selected active
input, using the exact competitor in JSE5. Its finite jump increments
have the ordinary compensator. This gives a direct stopped
Itô/compensation inequality without a nonsmooth diffusion Itô formula.

For an essential source, first use the finite-radius Pucci expression
at nearby equation points. It is continuous on the native classical
receiving region. The original Borel exterior positive contribution
is bounded by the global maximum gap times \(R_n^{-\sigma}\).
This is the same precise exceptional-set mechanism as NED/NET,
now at the joint input contact.

Stop at the TRUE output exit. Included receiving inputs remain inside
\(K_n\), so JSE6 applies also to the exit jump and retains its actual
postjump envelope value. That value is not replaced by the last
interior value.

## JSE5. Stopped budget and removal of the annuli

The initial output phase is the corresponding original native anchor,
including its original velocity. The same input anchor is an admissible
competitor with zero penalty, so \(D_i(0)\le C\alpha\), independently
of \(A,B\).

Let \(\tau\) be a fixed output localization exit. The stopped
compensation inequality yields, with positive structural constants,
\[
E D_i(t\wedge\tau)
+c\,E\int_0^{t\wedge\tau}
 \int_{\rho_n<|w|<R_n}
 \left(|\delta_w^2F_{n,i}|
                   +\mathcal E_{n,i}(w)\right)\nu(dw)\,ds
\]
\[
\le C\alpha+C(A+B)\rho_n^{2-\sigma}
+C R_n^{-\sigma}\int_0^tE D_i(s\wedge\tau)\,ds.
\tag{JSE13}
\]
The input curvature is evaluated at the actual selected input pair.
The global maximum increment at the stopped endpoint is bounded by
JSE1. The large-tail debt is nonnegative and is paid by Gronwall.
For \(R_n\ge1\), the resulting constant is structural:
\[
\sup_{t\le1}E D_i(t\wedge\tau)
+E[\text{both annular work clocks}]
\le C\{\alpha+(A+B)\rho_n^{2-\sigma}\}.
\tag{JSE14}
\]

The actual output kernels have one fixed stable upper bound.
Their symmetric-truncation drifts vanish. For any
\(\beta'<\min(1,\sigma)\), the ordinary stable maximal-moment argument
bounds \(E\sup_{t\le1}|C_t|^{\beta'}\), uniformly in both annular
cutoffs, and \(X=X_0+\int C\) has the same type of bound.
Choose \(\beta'\) larger than the confinement exponent.
These moments control output exits and the polynomial envelope tails.

At fixed alpha, retain the tag, output path, active input occupation,
and relaxed mark-control measure. The quadratic bounds JSE3 and
JSE14 make the input displacement tight in time occupation.
The finite-annulus martingale problem is tight by the stable upper
bound. Its limit retains \(X'=C\); on every fixed mark annulus its
predictable kernel lies in \([l,u]\), so the complete limiting kernel
has these bounds. Small-jump second moments vanish with their cutoff,
excluding an added continuous velocity martingale or an unrecorded
symmetric drift.

Local uniform convergence of the native fields and envelopes identifies
the active input support. For each fixed finite receiving annulus,
the two nonnegative work integrands are continuous in the retained
compact variables. Pass their lower bounds first, then increase the
output localization and receiving radii and decrease the inner radius.
This is the same retained-control compactness structure as MRP,
with the joint active input added as an explicit control variable.

The limiting actual law has the following properties. It is an exact
kinetic stable-comparable process
\[
X_t=X_0+\int_0^t C_s\,ds,\qquad l\le a(t,\omega,w)\le u,
\tag{JSE15}
\]
with an immutable label and a predictable relaxed probability measure
\(\mu_t(dy\,dv\,da)\) supported on active joint-envelope contacts.
The original row need not survive as a pointwise function of the
output phase; only the actual admissible kernel and retained active
control are asserted. A unique feedback or a unique martingale problem
is not claimed.

On this law,
\[
\sup_{t\le1}E[M_i(t)-G_i(t,X_t,C_t)]\le C\alpha,
\tag{JSE16}
\]
and
\[
E\int_0^1\!\int\!\int
 \left(
 |\delta_w^2F_i(t,y,v)|
 +\delta_w^2G_i(t,X_t,C_t)-\delta_w^2F_i(t,y,v)
 \right)\nu(dw)\,\mu_t(dy\,dv\,da)\,dt
\le C\alpha.
\tag{JSE17}
\]
Both summands are nonnegative on the active graph. Constants are
independent of \(A,B\); small-annulus and native indices may depend
on them at fixed alpha. In particular
\[
E\int_0^1\int|\delta_w^2G_i(t,X_t,C_t)|\,\nu(dw)\,dt
\le C\alpha.
\tag{JSE18}
\]

Finally JSE3 gives the actual input/output displacement estimates
\[
E\int_0^1|v-C_t|^2\,d\mu_t\,dt\le C\alpha/B,
\]
\[
E\int_0^1|y-X_t|^2\,d\mu_t\,dt
\le C\alpha(1/A+1/B).
\tag{JSE19}
\]
These are proved on the same new law as the curvature clocks.

## JSE6. A fixed-core variant and its explicit debit

If the small center kernel is instead replaced by a fixed constant
row \(a_0\in[l,u]\) on \(|w|\le r\), the full input-curvature and
receiving-gap work can still be retained with a debit. To check this,
write \(f=\delta_w^2F_i\), \(g=\delta_w^2G_i\), and
\(b_t=B+A t^2\). Then \(g\ge f\), \(f\le2b_t|w|^2\), and
\(g\ge-2b_t|w|^2\). A direct split into \(f\ge0\) and \(f<0\) gives,
for every original \(k\in[\lambda,\Lambda]\),
\[
a_0g-kf\ge l(g-f)+l|f|-C b_t|w|^2.
\]
For \(f<0\), subtracting the two desired work terms leaves
\((a_0-l)g+(k-2l)|f|\), bounded below by the semiconvexity of \(g\).
For \(f\ge0\), use \(g\ge f\) and the contact upper bound for \(f\).
Thus even the inner full work is paid, with adverse integral at most
\[
C(A+B)r^{2-\sigma}.
\tag{JSE20}
\]
The same stopped construction then gives a height/work bound of order
\[
C\{\alpha+(A+B)r^{2-\sigma}\}.
\tag{JSE21}
\]
This is a direct estimate on the actual rebuilt law, not a transfer
of JSE16 from its full-stable law. It is not uniform as a positive
fixed \(r\) is held while \(A,B\) are sent to infinity.

The Galilean joint envelope, or an ordinary joint envelope plus its
paid horizontal discrepancy, can therefore be used in a concrete
finite-core gate. The core debit and the common-component constants
must both be retained.

## JSE7. Remaining obligation

JSE produces a true kinetic law with a fixed stable interval, an
\(O(\alpha)\) raw-envelope height budget, full input curvature, and
the receiving-envelope gap. It preserves the original native source
through an extremal-row inequality and pays all active-input changes.

It does not prove that the two labeled output occupations have a
common positive component. The kernels still have arbitrary feedback
at infinitely many small marks. The fixed-core alternative has the
explicit debit JSE20. Existing polynomial fixed-core communication
bounds do not, by themselves, balance that debit with the logarithmic
sharp two-envelope gain.

Consequently neither an old-law stopping estimate nor a finite-clock
density theorem can be attached to JSE15 without its own hypotheses.
The original unrestricted Hölder target remains unresolved.
