# JMR35 — Transported joint Moreau regularization retains genuine contacts

20 November 2026. Author: `/root/envelope`.
**Auxiliary all-order regularization and original-row transfer algebra.
Independent audit requested.** The actual-law statements below retain an
explicit calculus hypothesis. A separately proved generic-feature calculus
may discharge it; no density of the original occupation law is assumed here.
The unrestricted target remains open.

Exact current inputs: LSP35
`8b6facc10880fe5961a009ff10333741f638b430`;
HNU35 `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`, independently audited at
`902bbdbd0faa8bbbdccbfc62dc603a766d719d4c`;
OAC35 `ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`.
GAC35 `root_generic_features_actual_law_calculus.md`,
`f6bed0013f753cdfe13d079e06053c5cbff3d3c6`, was read in full after
this construction; it supplies the calculus hypothesis below when its
independent-feature assumptions and parameter order are imposed. Its
independent audit subsequently found no gap at exact blob
`f5acf1b92f63e115e57468a986488ce7348a7c71`.
ASL35 `original_adaptive_label_penalty_on_original_subcritical_law.md`,
`7136458b370f85662e77fcf0d62fdeb4aedbc09a`, is the separately written
original-law self-target calculation; the needed algebra is reproduced
here rather than presumed from the identifier.
The self-target composition and original-height-stop tail argument were
proposed independently by `/root/original_law`; their complete algebra is
reconstructed below. The joint Moreau extension removes their immediate
small-mark restriction sigma<1.

Prior-route search found and read in full:
SMR31 `communication_joint_moreau_determinant_reserve.md`,
`dae18061c0421ad82c55004e81a6dd930de52f1e`, and its audit
`6fb7dfb9d1fc699285cc9e7659239973a0cdd136`;
SCM32 `alternative_semiconcave_uniform_mollification_source.md`,
`b4c68977385d1d6a635f03053c869feba41cf9d7`, and its audit
`e01046aaa6ef03592ea57990b0262d1ce1f4609a`.
Exact retrieved copies are under `../provenance/envelope_sources/`.
SMR retains a smooth determinant reserve, not an original rough-law chain
rule. SCM pays averaged contacts on a newly constructed compatible law.
Here the finite genuine contact representation and one-atom gap survive
the regularization, and the row comparison is explicitly against a given
ORIGINAL law. The regularization price is not declared small.

## J1. Inputs, common label extension, and joint target value

Write z=(x,v), m=2d, D=partial_t+Bz dot grad_z, with Bz=(v,0)
or the one fixed opposite reflection. Put

    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2,
    L_k u=(1/2) integral delta_w^2 u k(t,z,w)nu(dw),
    lambda<=k(t,z,w)=k(t,z,-w)<=Lambda.

At a fixed classical stage the bounded global fields F>=0 and
0<=ell<=1 have finite classical derivatives on the needed source
compacts. Their original full-row certificates are

    (D+L_k)F<=A-B,                     B>=0,
    |(D+L_k)ell|<=a+epsilon B,
    Gamma_k(ell)<=epsilon B+e,          e>=0.             (J1)

Global sharp certificates are not required if OAC's scalar localization
and honest source stops are used. All actual contacts must lie in the
sharp original source region. Original receiving tails remain included.

For native HNU inputs use ONE common exterior label extension for all
target parameters h: for example

    F_hat=chi_j F_original,
    ell_hat=chi_j ell_original+(1-chi_j)/2.              (J2)

HNU's endpoint-specific exterior convention is replaced only for this
joint construction. Its pure witnesses lie in chi_j=1, its endpoint
sign eta(ell_hat-i)>=0 still holds, and its full-tail error remains
C R_j^(-sigma). Every HNU localization and original-receiver correction
therefore applies with this common extension. A bounded nonnegative
generic atom feature perturbation of size delta adds O(delta) to A
and to point-mass competitor costs; it does not change the argument.

Let q=q_L be HNU's fixed transported, convex, linear-minus-log penalty,
with

    Dq=0,       0<=Hess q<=C_q I,       |grad q|<=L_q.   (J3)

Define the constrained convex cost

    H(t,y,b)=inf_(mu probability, E_mu a=y, E_mu ell=b)
                              E_mu[q(t,a)+F(t,a)],      (J4)

with value infinity when b is infeasible. Its closed convex
representation is used; at every finite active point below the
minimizers are genuine original atoms, by the compactness argument.
For kappa>=1 put

    Gamma_kappa(t,y,h)
       =inf_b [H(t,y,b)+(kappa/2)(b-h)^2].              (J5)

The unique minimizing mean label is b(t,y,h). At fixed h, LSP's proof
gives an active probability with at most m+2 atoms. Convexity of H and
strict convexity of the label penalty give uniqueness of b even when
the original probability is not unique. The value is jointly convex
in (y,h).

Native HNU pure phase-MEAN witnesses for both endpoint labels can be
mixed without changing the phase mean. Consequently on a fixed
buffered center region,

    0<=Gamma_kappa(t,y,h)<=C_w,       0<=h<=1,           (J6)

uniformly in kappa and the late native indices.

There is also a uniform bound for the multiplier

    eta(t,y,h)=kappa[b(t,y,h)-h].                        (J7)

To see this without an endpoint loss, first apply HNU with the COMMON
extension J2 at h=0 and h=1. Its uniform all-atom compactness gives
|eta(t,y,0)|, |eta(t,y,1)|<=M_eta. At fixed y the convex function
h -> Gamma_kappa has derivative -eta. Its derivative is monotone, so

    |eta(t,y,h)|<=M_eta for ALL h in [0,1].              (J8)

The standard derivative assertion here also follows directly by
testing the old optimal probability at h+s and reversing the test;
compactness and uniqueness of b identify the limit. No selection
derivative is taken.

For completeness J8 yields uniform actual contacts also at intermediate
h. Recenter the effective support obstacle as
q+F+eta(ell-i), where i=0 if eta>=0 and i=1 if eta<0.
It is >=q. Its support level is

    Gamma_kappa+eta^2/(2kappa)+eta(h-i)
                         <=C_w+M_eta^2/2+M_eta.

The local phase normal bound follows from J6. HNU's already chosen
strict recession margin q(a)-P|a| -> infinity therefore confines EVERY
positive atom to one compact, uniformly in h,kappa and native stage.
This argument does not require a lower bound on its weight.

## J2. A transported JOINT Moreau envelope

Set A_t=A_0 exp(-tB), Q_t=A_t^T A_t, and fix 0<r<=r_0. Define

    Gamma_kappa^r(t,z,h)
       =inf_(y,b) [H(t,y,b)
                 +|A_t(y-z)|^2/(2r)+(kappa/2)(b-h)^2],
    q^r(t,z)=inf_y [q(t,y)+|A_t(y-z)|^2/(2r)],
    K^r(t,z,h)=Gamma_kappa^r(t,z,h)-q^r(t,z).           (J9)

This is a joint Moreau envelope in phase and label. The minimizing
pair (y,b) is unique: the objective is the sum of a convex function
and a strictly convex quadratic in (y,b). Let p=grad_z Gamma_kappa^r.
The optimality relation is

    p=Q_t(z-y)/r in partial_y Gamma_kappa(t,y,h),
    partial_h Gamma_kappa^r=kappa(h-b)=-eta.             (J10)

A short direct regularity proof avoids any differentiability of H.
For two inputs U=(z,h), U' and minimizers V=(y,b), V', put
M=diag(Q_t/r,kappa). Monotonicity of partial H gives

    [M(U-V)-M(U'-V')] dot(V-V')>=0.

Hence the map U -> U-V is nonexpansive in the M norm. Testing the
old minimizer at the new input gives the differentiability of the
value with gradient M(U-V), and the preceding inequality gives its
Lipschitz bound. Thus, in the distributional matrix sense,

    0<=Hess_(z,h) Gamma_kappa^r
                              <=diag(Q_t/r,kappa).     (J11)

In particular it is jointly C1,1 at the finite stage; this is not
an extra C2_x assumption on the original theorem. At fixed z the
mean-label map h -> b is 1-Lipschitz.

Every phase slope of Gamma_kappa lies in the recession ellipsoid
of q, so |p|<=L_q with harmless fixed metric constants. Therefore

    |y-z|<=C r,       |grad_z K^r|<=C L_q.              (J12)

Choose r_0 so that these mean points stay inside the buffered region
where J6--J8 apply. The genuine active atoms at y are then uniformly
compact. The Moreau operation moves the MEAN by O(r); it does not
make each atom O(r)-close to z.

Because H>=q at its phase mean, and because the label penalty is
nonnegative,

    K^r>=0 globally,
    0<=q-q^r<=C r,
    K^r(t,z,h)<=F(t,z)+(kappa/2)|ell(t,z)-h|^2+C r.     (J13)

The middle bound follows by q(y)>=q(z)-L_q|y-z| and completing the
quadratic. The last bound tests the single original atom at z.
In particular the self-target value is at most F+Cr.

The map A_t is transported, so simultaneous free transport of z,y
leaves the proximal cost unchanged. Direct substitution in J9 gives

    D q^r=0.                                           (J14)

The smooth convex q has a smooth unique prox minimizer, so q^r is
smooth, with Hess q^r bounded by a fixed C_q and with the same linear
recession as q. These claims also follow by differentiating the
invertible map y -> y+r Q_t^(-1)grad q(y); its derivative is similar
to a positive definite matrix.

## J3. Original source and one-atom gap survive exactly

Let mu=sum_l theta_l delta_(a_l) be any active genuine probability at
the unique mean y, with b=sum theta_l ell(a_l). There are at most
N=m+2 atoms. Define eta=kappa(b-h).

At a point of material differentiability, the fixed-competitor
Danskin argument gives

    D_z K^r(t,z,h)
        =sum_l theta_l [D F(a_l)+eta D ell(a_l)].        (J15)

The q and proximal material terms are both exactly zero. This formula
holds for every active probability whenever the derivative exists.
It is a pointwise ordinary-envelope calculus statement, not yet a
trace on an arbitrary singular occupation measure.

For an original mark w at atom l, put u=theta_l w and

    d_l=theta_l[ell(a_l+(0,w))-ell(a_l)].

Move that ONE original atom, and move the center from z to z+(0,u).
The candidate phase mean moves from y to y+(0,u), so its proximal
penalty is UNCHANGED. Let G_l^h(t,z,w) be the full candidate objective
minus Gamma_kappa^r(t,z+(0,u),h). It is nonnegative and uses the literal
original receiver. Direct expansion gives

    Delta_u K^r
       =theta_l Delta_w(F+eta ell)(a_l)
          +theta_l Delta_w q(a_l)-Delta_u q^r(z)
          +(kappa/2)d_l^2-G_l^h.                       (J16)

The pulled row is the same finite-atom row as LSP,

    k_hat(u)=sum_l theta_l^sigma
                           k(t,a_l,u/theta_l),
    lambda_*<=k_hat<=Lambda_*,
    lambda_*=lambda N^(-(sigma-1)_+),
    Lambda_*=Lambda N^((1-sigma)_+).                    (J17)

Zero-weight slots are omitted. Pairing J16 and using J1 gives

    D K^r+L_(k_hat)K^r
       <=A+M_eta a+(kappa/2)e+P_q^r
          -[1-M_eta epsilon-(kappa/2)epsilon]
                                     sum_l theta_l B(a_l)
          -sum_l integral G_l^h k(t,a_l,w)nu(dw),      (J18)

on the native uniform-multiplier scope. Without J8, replace M_eta
by kappa in this displayed allowance.

Here the full combined penalty is

    P_q^r=(1/2)sum_l integral
       [theta_l delta_w^2 q(a_l)-delta_(theta_l w)^2 q^r(z)]
                                              k_l(w)nu(dw). (J19)

It must NOT be split into separate full operators of linearly growing
q and q^r when sigma<=1.

## J4. The complete q-tail price is uniform in r,kappa and tiny weights

On the declared compact center/contact range,

    |P_q^r|<=C,       0<r<=r_0<=1,                     (J20)

with dependence on the fixed q_L, contact range, d,sigma,lambda,Lambda.
Here is a direct full-tail verification. The difference q^r-q is
bounded by Cr and has uniformly bounded Hessian. Replacing q^r by q
inside J19 costs at most a constant: for each l split at |w|=1/theta_l
and use min(C theta_l^2|w|^2,Cr). Its stable integral is bounded by
C theta_l^sigma (or directly by uniform small curvature and bounded
height); summing the finitely many slots is harmless.

For the remaining combined q increment, |w|<=1 uses bounded Hessian
and costs C theta_l|w|^2. For 1<|w|<1/theta_l, the absolute paired
expression is at most C theta_l|w|, using the global slope bound.
Its integral is bounded respectively by C theta_l^sigma,
C theta_l log(1/theta_l), or C theta_l according as sigma<1,
sigma=1, or sigma>1.

For |w|>=1/theta_l use the explicit linear-minus-log asymptotics of
q_L. The terms linear in theta_l|w| cancel EXACTLY in each original
row. The remaining expression is bounded by

    C[theta_l(1+log(2+|w|))
                    +1+log(2+theta_l|w|)].

Its integral over this tail is at most
C[theta_l^sigma+theta_l^(1+sigma)|log theta_l|].
All constants are uniform for compact a_l,z and the fixed time strip.
The sum is finite because there are N fixed slots. This proves J20
without a fictitious stable second moment or a positive lower bound
on the weights.

## J5. Every-order original-row comparison on a genuine height stop

For frozen h, J11 and J3 imply

    |delta_u^2 K^r|
       <=min(C(1+r^(-1))|u|^2,C L_q|u|).               (J21)

Consequently

    integral_(|u|<1)|delta_u^2 K^r|nu(du)<=C J_sigma(r),
    J_sigma(r)=
       1,                         sigma<1,
       1+log(1/r),                 sigma=1,
       r^(1-sigma),               sigma>1.             (J22)

The split is at |u|=r. This is the precise regularization cost.
For sigma>=1 it diverges as r decreases, but is uniform in the
native stage and kappa at every fixed r>0.

Now fix a GIVEN honest original kinetic law with generator
D+L_(k(t,z)), and a bounded honest stop tau. Assume its sending
centers remain in the declared compact and satisfy F<=M before tau.
The true post-jump exit value is retained. Its original source ledger is

    E F_tau+E integral_0^tau B(s,Z_s)ds
                        <=Q_0:=E F_0+A T.              (J23)

At a live sender freeze h=ell(t,z). Put

    R_row=(L_(k(t,z))-L_(k_hat))K^r(t,z,h).

The positive part is bounded by a structural multiple of the
absolute paired curvature. J22 pays small marks. For |u|>=1,
nonnegativity and J13 give

    |delta_u^2 K^r|
       <=F(z+u)+F(z-u)+2F(z)+C r
          +(kappa/2)(|Delta_u ell|^2+|Delta_(-u)ell|^2).
                                                               (J24)

Under the ORIGINAL jump compensation, every large-jump receiving
F is <=M unless that jump is the true exit, in which case its
positive value is bounded by F_tau. Therefore

    E sum_(s<=tau,|Delta V_s|>=1) F(s,Z_s)
                          <=C M T+E F_tau.             (J25)

The stable lower bound converts the desired nu integral to this
actual original jump sum. J1 and J23 pay the squared-label part.
Thus

    E integral_0^tau (R_row)_+ ds
       <=C[J_sigma(r)T+MT+Q_0
                    +kappa epsilon Q_0+kappa e T+rT]. (J26)

This includes ALL large original receivers. It never bounds them by
the pre-exit height M. No density of the original law is needed.
For native cutoff inputs, append HNU's explicitly vanishing original
receiver corrections before returning to the literal original fields.

## J6. Self-target composition absorbs its cross term into the SAME gap

Let

    U^r(t,z)=K^r(t,z,ell(t,z)),       b_self=b(t,z,ell(t,z)).

At a sender h=ell(z), write eta_s=kappa(b_s-h). For an actual center
mark u, put e_u=ell(z+u)-ell(z), and let b_r^h be the FIXED-h optimum
at z+u, eta_r=kappa(b_r^h-h). The kappa-Lipschitz derivative in h gives

    K^r(z+u,h+e_u)-K^r(z+u,h)
                         <=-eta_r e_u+(kappa/2)e_u^2. (J27)

For each original atom mark u=theta_l w, let

    S_l=b_r^h-(b_s+d_l).

The strong convexity argument applied to candidate and optimum gives

    G_l^h>=(kappa/2)S_l^2
             +|A_t[y_r^h-(y_s+(0,u))]|^2/(2r).         (J28)

Indeed mixing the two underlying probabilities also mixes their phase
means; the proximal cost is convex and the label penalty supplies
exactly the stated strong-convexity gain. No assumption that the two
candidate means coincide is needed in this Moreau version.

Since eta_r-eta_s=kappa(d_l+S_l), Young's inequality yields, for every
delta>0,

    (eta_s-eta_r)e_u+(kappa/2)e_u^2
       <=delta G_l^h+(kappa/2)d_l^2
                                  +kappa[1+1/(2delta)]e_u^2. (J29)

Average in l with the ACTUAL mark weights

    pi_l(u)=theta_l^sigma k_l(u/theta_l)/k_hat(u).

The original center row divided by k_hat is at most
rho=Lambda/lambda_*. Taking delta=1/(2rho) absorbs at most half
of the SAME gap in J18. Moreover

    integral E_pi d_l^2 k_original nu
          <=rho[epsilon sum_l theta_l B(a_l)+e],
    integral e_u^2 k_original nu<=epsilon B(z)+e.       (J30)

The material chain rule contributes -eta_s D ell. Combined with
-eta_s L_original ell from J27, this is the actual ORIGINAL source
of ell; there is no leftover L_hat ell-L_original ell.

If

    M_eta epsilon+(1+rho)kappa epsilon/2<=1/2,           (J31)

the resulting complete source inequality is

    (D+L_original)U^r
       <=A+2M_eta a+C_rho kappa e+C_q+R_row
          +C_rho(M_eta+kappa)epsilon B(z)
          -(1/2)sum_l theta_l B(a_l)
          -(1/2)sum_l integral G_l^h k_l nu.            (J32)

The constant C_q is J20. Every negative resource is at its genuine
original source/receiver, and the additional center birth is exactly
the one paid by J23.

## J7. Conditional actual-law ledger and label work

Assume, in addition to J23, that the genuine-source Danskin derivatives
and the generalized Ito passage for U^r are valid on this SAME
original law. This is a real hypothesis: ordinary center a.e. time
differentiability alone does not supply a trace on a singular law.
At a fixed classical stage J11 supplies the needed uniform small-mark
second derivative bound; a generic separating-feature uniqueness
argument is a possible way to supply the remaining time trace.

More precisely, GAC35 supplies this hypothesis on the prescribed law
by adding a size-delta uniformly summable smooth LINEAR atom feature
family, chosen independently after that law and the center label are
fixed. Its unique genuine kernel exists at actual occupation and
original receiving annuli almost everywhere in the feature parameters.
The active-graph time slopes then converge there, and J11 pays full
generator convergence for every sigma<2. A constant shift restores
nonnegativity. This gives a corollary of the present estimates with
O(delta) source and initial-cost corrections, and the exact HNU full
receiver-tail corrections. It does not select a different original law.
The statement without generic features retains the calculus premise.

Under this stated calculus hypothesis, J13, J23, J26, and J32 give

    E U^r_tau
      +(1/2)E integral_0^tau [
          sum_l theta_l B(a_l)+sum_l integral G_l^h k_l nu]ds
                          <=Q_r,                       (J33)

where Q_r can be chosen as a structural multiple of

    E F_0+C r
      +[A+2M_eta a+C_q+J_sigma(r)+M]T+Q_0
      +(M_eta+kappa)epsilon Q_0+kappa e T.              (J34)

Thus Q_r is uniform in the late native stage and kappa at fixed r
when kappa epsilon is bounded and kappa a,kappa e are paid.
The actual O(alpha) native source and positive C_0 remain in this
quantity. Native use chooses kappa alpha small; no source is silently
set to zero.

At the receiver, h -> b(t,z+u,h) is 1-Lipschitz. Hence

    |Delta b_self|^2<=3[d_l^2+S_l^2+|e_u|^2].           (J35)

The actual original atom-marking lift, J28, J30, and J33 therefore give

    E sum_(s<=tau)|Delta b_self(s,Z_s)|^2
       <=C[(epsilon+1/kappa)Q_r+epsilon Q_0+eT].        (J36)

All jumps through the real exit are included. The mean phase of the
selected actual contact probability satisfies |y-Z_s|<=Cr globally.
At LIVE centers in the buffered J8 region, its mean label differs
from the actual center label by at most M_eta/kappa. This latter
uniform multiplier bound is not asserted at a true jump exit outside
that region; J36 and J37 still include the true exit without using it.
These are distinct statements: neither says every genuine atom is
close to the center.

There is a further phase reselection estimate. Let y_self denote the
unique mean phase at the self-target. Joint proximal monotonicity at a
fixed post-center and targets h,h+e gives

    |A_t[y(h+e)-y(h)]|^2/r
          +kappa|b(h+e)-b(h)|^2
       <=kappa e[b(h+e)-b(h)]<=kappa e^2/4
                              +kappa|b(h+e)-b(h)|^2.

Equivalently, after completing the scalar square directly, the first
term is at most kappa e^2/4. Combining this with the phase part of J28
proves

    E sum_(s<=tau)|Delta y_self-(0,Delta V_s)|^2
       <=C r[Q_r+kappa epsilon Q_0+kappa eT].           (J37)

The completing-square step uses
e Delta b-(Delta b)^2<=e^2/4; it does not drop a negative term.
Since r J_sigma(r) tends to zero for every sigma<2, the explicit
regularization price is compatible with vanishing phase-MEAN jump
reselection on a suitable native diagonal. This remains a statement
about the unique mean. The original contact probability can retain a
nonzero internal spatial or velocity variance.

## J8. What remains after the regularization

At each fixed r>0 this construction supplies finite genuine contacts,
a paid original-row gap and birth ledger, and small label reselection
on a prescribed original law, subject only to the displayed actual-law
calculus hypothesis. It works for all 0<sigma<2 with the explicit
J_sigma(r) price. It does not construct a new original law, infer its
density, or replace it by a contact image.

The barycentric mean approaches the genuine center as r decreases.
The spread of the underlying probability can remain of order one.
The two native colours can still use different compact representations
of almost the same center. Thus even after the separate calculus
hypothesis is discharged, a phase-current or receiving-fidelity
argument remains necessary for the target theorem.
