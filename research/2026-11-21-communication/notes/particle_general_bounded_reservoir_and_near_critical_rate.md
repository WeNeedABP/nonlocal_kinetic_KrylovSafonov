# GRC36 — A sharp bounded reservoir and almost reciprocal-height source rates

21 November 2026. Author: /root/height_particles.
**New actual-law auxiliary theorem; independent audit requested.**
The full target and spatial communication gate remain open.

This unifies BRR36's receiving-height payment and strengthens its sender
tradeoff. Any bounded increasing concave reservoir pays the true receiving
height after thinning by its derivative. A log-convex derivative also
has a full-row persistence estimate with no height or velocity moment.
The reservoir can remain bounded while its sender damping is as weak as
1/[H (log H)^(1+epsilon)] at large H. The claim concerns the same actual
particle law throughout.

## 1. Actual law, clock, and source scope

Use HSP35 v2's actual augmented particle law and its complete ordinary and
singular source-control inequalities. The physical phase is (X,V),
X'=V, and the complete predictable velocity row is even with density
between lambda |w|^(-d-sigma) and Lambda |w|^(-d-sigma), 0<sigma<2.
There is no source-receiver symmetry assumption.

The actual height H is nonnegative and finite at all times on the
buffered strip. For each M, its bounded coordinate

    H_M = M H/(M+H)

has ordinary source A_u H_M<=A and singular source B_u H_M<=0. Singular
activity fixes the physical phase. Pure vertical diffusion and vertical
jumps may remain and must be included. HSP supplies the actual martingale
and optional interpretation; no nonlocal singular control is identified
with the instantaneous particle state without that interpretation.

Let S be an honest bounded stopping time. First assume [S,S+delta] is a
conservative legal strip for this actual law. H_S,V_S need only be finite
almost surely. A true exit version is recorded separately below.

Fix a receiving probability density rho and a bounded positive sender
rate

    j(v)=c0<v>^(-m),       m=d+sigma,
    j(v)rho(u)<=lambda |u-v|^(-d-sigma).                 (G1)

A bounded compactly supported rho satisfies this after reducing c0.
STR36 supplies the full positive Student version when the full receiving
and exterior law is available. Every actual receiver and overshoot is
retained. A native-height conclusion also requires HSP's genuine
all-time own-height trace on precisely this carrier.

## 2. General reservoir and exact receiving identity

Let phi be C^2, increasing and concave on [0,infinity), with

    phi(0)=0,       0<w(h):=phi'(h)<=1,
    L:=sup_(h>=0) phi(h)<infinity.                     (G2)

Set

    D_phi(h,h')=phi(h)+w(h)(h'-h)-phi(h')>=0.

The elementary identity is

    w(h)h'=D_phi(h,h')+h w(h)-phi(h)+phi(h').           (G3)

Concavity and phi(0)=0 imply h w(h)<=phi(h). Hence

    w(h)h' <= D_phi(h,h')+L,       h,h'>=0.            (G4)

There is no large-versus-small receiver split and no discarded overshoot.
For phi(h)=Rh/(R+h), G4 is the sharper bound

    [R^2/(R+h)^2]h' <=D_R(h,h')+R.                    (G5)

The previously audited BRR bound 6D_R+2R remains valid; G5 improves its
constants without changing the archived proof or its scope.

The actual concavity formula pays

    E[sum_(S<r<=S+delta) D_phi(H_(r-),H_r) | F_S]
       <=phi(H_S)+A delta.                            (G6)

Here the sum includes ALL actual height jumps, including physical jumps
with a height change and purely vertical jumps. Continuous concavity
debit and negative finite variation are nonnegative payments and can be
discarded only from this upper bound.

For a direct bounded-coordinate justification, apply Ito's concavity
formula to phi(H_M). The actual coordinate H_M-At is a supermartingale;
its decreasing compensator, the continuous term -phi'' d[H_M]^c/2,
and every D_phi(H_M-,H_M) are favorable. The source is at most
A phi'(H_M)dt<=A dt. Localize the actual martingale and pass by Fatou in
the nonnegative debits. Then M increases to infinity, using the bounded
entrance phi(H_M(S))<=L and pointwise convergence of each jump debit.
This proves G6 without requiring E H_S<infinity. Equivalently one may
first prove it on HSP's finite-mean initial components and sum their
original, unnormalized masses.

Mark the genuine finite-rate base channel j(V_-)rho(u)du with the
additional predictable SENDER acceptance w(H_-). Thus

    a_phi(r)=j(V_(r-))w(H_(r-))<=c0,                   (G7)

and the selected receiving velocity remains exactly rho. All physical
jumps and the unchanged original future remain in the law.

Let p0 in [0,1] be the base-channel acceptance probability at a physical
jump. Taking the mark expectation first, G4 gives

    E[sum_selected H_post | F_S]
       =E[sum_physical p0 w(H_-)H_post | F_S]
       <=E[sum_all_height_jumps D_phi | F_S]
                            +L E[sum_physical p0 | F_S]
       <=phi(H_S)+(A+c0 L)delta
       <=L+(A+c0 L)delta.                            (G8)

For the first inequality a physical jump with unchanged height has
D_phi=0; G4 still applies. One may also avoid any unbounded H at the
intermediate step: w(H)<=w(H_M), so apply G4 to H_M-,H_M and then let
M increase on the actual selected receivers. The base count has
compensator at most c0 dt. No receiving height is used in its selection.

G8 is ONE global all-mark reservoir. Overlapping descendant generations
cannot each spend its right side anew. It gives a first moment for the
ACTUAL limiting auxiliary receiver height and, under the native trace,
for its native own height. It does not assert uniform integrability of
prelimit receiving marks before a possible vertical relaxation.

## 3. Log-convex derivatives give a full joint generator inequality

For quantitative source persistence suppose additionally

    log w is convex,
    b(h):=-(log w)'(h) lies in [0,b_*],    b_*<infinity. (G9)

In particular w itself is convex. Work first with H_M. Let K>0 be a
smooth physical test. At a joint jump put

    a=K_receiver/K_source,       y=H_M,receiver-H_M,source,
    b=b(H_M,source).

Log-convexity gives w(h+y)/w(h)>=exp(-b y). The scalar inequality

    a exp(-b y)-1+b y >= log a                        (G10)

holds for a>0 and real b y: with z=log a-b y it is just
exp(z)-1-z>=0. Therefore

    a w(h+y)/w(h)-1+b y >=log a.                      (G11)

This includes b=0. The actual receiving constraint h+y>=0 only narrows
the allowed values and is never dropped from the process.

Subtract K w'(H_M) times the complete height generator from the joint
generator of K w(H_M). G11 bounds the remaining jump by
K w(H_M) log(K_receiver/K_source). The physical small-mark compensator
is exactly the one of log K because grad(log K)=grad K/K. Its odd linear
part has zero symmetric integral under the original even row. No
truncated-row replacement is made. Physical transport contributes
w(H_M)(partial_t+v.grad_x)K. Pure vertical jumps have a=1 and a
nonnegative convex remainder; continuous vertical diffusion contributes
K w''(H_M) times its nonnegative variance coefficient. There is no
physical or mixed continuous diffusion in the admitted HSP closure.

Thus the complete ordinary inequality is

    (partial_t+A_u)[K w(H_M)]
       >= A K w'(H_M)
          +w(H_M)(partial_t+v.grad_x)K
          +K w(H_M) L_k(log K).                      (G12)

Here w'<=0 and A_u H_M<=A justify the direction of the first term.
The last operator is the ORIGINAL physical row, on all marks. One
must check its full-tail integrability for the chosen K; it is checked
below rather than presumed for an arbitrary Gaussian.

For the singular source, physical phase is fixed and convexity gives

    B_u[K w(H_M)]>=K w'(H_M) B_u H_M>=0.              (G13)

This pointwise control inequality is integrated on the actual singular
source state. Neither its location nor its height coordinate is replaced
by an unproved path-local version. It includes all vertical remainders.

## 4. The fixed Student sender needs no velocity moment

Take K(v)=<v>^(-m). Uniformly over every admitted even row,

    L_k log K(v)>=-C_(d,sigma,Lambda,m),   all v.      (G14)

Indeed log K=-m log<v>. The Hessian of log<v> is globally bounded.
Pairing the marks with |w|<=1 bounds the upper increment of log<v>
by C|w|^2, integrable because sigma<2. For |w|>1,

    log<v+w>-log<v> <=log C+log<w>.

The full far-tail integral of this upper bound is finite because
sigma>0. This proves the needed LOWER bound for L log K without
requiring a velocity moment or an integrable power K^q. The negative
far increment may be retained; its absolute value is also bounded by
C+log<w> using the reverse triangle product, so this particular
L log K is well-defined.

Since w'=-b w and K has no physical transport derivative, G12--G14 give

    (partial_t+A_u)[K w(H_M)]>=-c_phi K w(H_M),
    c_phi=A b_*+C_(d,sigma,Lambda,m),                  (G15)

with nonnegative singular contribution. The bounded tests and cutoffs
are admitted by the same HSP transported-cutoff/activity extension as
BRR. At fixed M all height derivatives are bounded. The physical test
and its generators are bounded, and G14 handles the complete tails.

Since w is decreasing and integrable, w(h) tends to zero. The functions
w(H_M) converge uniformly on the compactified height space to w(H):
on H<=L0 use uniform convergence, while H>L0 and M>=L0 give
H_M>=L0/2 and hence w(H_M)<=w(L0/2). First increase M, then L0.
Bounded test values pass directly and favorable source defects pass by
Fatou. The integrating factor in G15 therefore gives the actual
conditional estimate

    E[j(V_(S+r))w(H_(S+r)) | F_S]
       >=exp(-c_phi r)j(V_S)w(H_S),    0<=r<=delta.    (G16)

It is a bounded submartingale/optional consequence, not a Markov or
independent-height assertion.

## 5. Positive first birth, exact product, and true exit terms

Let N be the number of selected events on [S,S+delta]. By G16,

    E[N |F_S]>=delta exp(-c_phi delta)a_phi(S).        (G17)

After the first selected event, the conditional expected additional
count is at most c0 delta. Consequently

    P(N>=1 |F_S)
       >=delta exp(-c_phi delta)a_phi(S)/(1+c0 delta)>0. (G18)

There is no uniform numerical lower bound over arbitrary finite but
unbounded initial H_S,V_S. On a fixed bounded initial set the bound is
quantitative. The first-event indicator is predictable before each
candidate mark, so the first-birth source still factors as
xi_first(dt,dx,dtag)rho(u)du. G8 pays its actual receiver H by domination
with all selected marks. Its future is the original unchanged future.

If the law is only legal before a true exit zeta, all count and height
upper bounds remain valid up to zeta, with the actual exit value retained.
The stopped version of G15 gives instead, for r<=delta,

    E[1_(S+r<zeta)a_phi(S+r) |F_S]
       >=exp(-c_phi r)a_phi(S)
         -E[1_(zeta<=S+r) exp(-c_phi(S+r-zeta))
                                      a_phi(zeta) |F_S].       (G19)

The rightmost term is the genuine exiting source weight, at most
c0 P(zeta<=S+r|F_S). It must be integrated and subtracted from G17
before asserting a positive live birth bound. A stopped physical path
is not silently continued with a full stable row. At equality conventions
for zeta, retain the actual exiting receiver in whichever term the
underlying stopped-law convention supplies.

## 6. An almost reciprocal-height rate from a bounded entrance reservoir

Fix epsilon>0, let ell(h)=1+log(1+h), and define

    phi_epsilon(h)=[1-ell(h)^(-epsilon)]/epsilon,
    w_epsilon(h)=1/[(1+h)ell(h)^(1+epsilon)].           (G20)

Then phi(0)=0, phi is increasing and concave, w(0)=1, and L=1/epsilon.
Its logarithmic slope is

    b(h)=[1+(1+epsilon)/ell(h)]/(1+h)<=2+epsilon,
    b'(h)=-[1+(1+epsilon)/ell(h)
                     +(1+epsilon)/ell(h)^2]/(1+h)^2<0. (G21)

Thus log w is convex and G9 holds with b_*=2+epsilon. Combining the
preceding results gives

    E sum_selected H_post
       <=E phi_epsilon(H_S)+(A+c0/epsilon)delta
       <=(1+c0 delta)/epsilon+A delta,                (G22)

and the conditional first-birth lower bound G18 with

    a_phi(S)=j(V_S)/[(1+H_S)(1+log(1+H_S))^(1+epsilon)],
    c_phi=(2+epsilon)A+C_(d,sigma,Lambda,m).           (G23)

This requires no entrance logarithmic moment. At high H it retains
substantially more senders than BRR's H^(-2) factor, at the explicit
bounded reservoir price 1/epsilon. Its exact rho is unchanged.

The scalar bounded-reservoir condition itself has a sharp limitation:
since L=int_0^infinity w(h)dh<infinity, no such derivative can obey
w(h)>=c/(1+h) for all sufficiently large h with c>0. The additional
logarithmic damping in G20 is one way to cross this integrability
threshold. This is a limitation of the specified bounded scalar
reservoir class, not a theorem excluding every source construction.

## 7. What this improves and what remains open

The exact identity G3 improves the global receiver-height ledger;
G11 supplies the joint physical/height mechanism retaining it under
log-convex sender weights; G20 makes the available family nearly
reciprocal in height without any entrance moment. All these statements
refer to actual marked receivers on the same full law.

They do not imply a later velocity product, a spatial density, a finite
collision-density clock, or a paid singular crossing trace. A geometric
or signed-current communication estimate must still use the actual
source and the real height/exit costs.

## Frozen inputs

- HSP35 v2, `../../2026-11-20-duality-contact/notes/original_singular_height_superposition_and_optional_trace_v2.md`,
  source `fe42198eb3ab21c7ab8715666a791b6ec58385e8`,
  independent audit `4b7feb677d0406be381122d05ae460d3480e22d3`.
- BRR36, `particle_bounded_resolvent_receiver_and_inverse_rate.md`,
  source `ccdb94ff0fec0979e51eb7a9b05972db879b187a`,
  independent audit `a8b6d886e2d317a744e27f431bd7a1772331534a`.
- STR36, `particle_full_student_receiving_channel.md`,
  source `b714ba4d29f3c1a5689aa7ed062452268f885747`.
- First-event construction from OFH36, source
  `645e4859cca9b40aeacf4b238c879fd7c1277f57`, and the historical FSR
  source listed there. The present theorem does not relabel that
  inherited exact product/unchanged-future construction.

