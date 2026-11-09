# Inserting the raw common field into the paired copied current

Date: 2026-11-09. Author: `/root/cohort_decoder`. Abbreviation: RIC.
Status: exact decomposition, paid raw-curvature part, and a scoped
obstruction to an instantaneous commutator bound; independent audit
requested. No target resolution is asserted.

This follows the request to use LHP's raw common field in the CBR
paired integrand, rather than propagate a birth density score. The
raw second-difference part has NO inverse-copy-scale loss. The
remaining term compares a true physical receiving field with a
different posterior at a shifted observation. It can be nonzero,
and can sustain positive copied current, even when the physical
field deficit and velocity curvature both vanish at that time.

## 1. Exact actual posterior and coefficient notation

At fixed physical time t and copy time tau>0, use one actual tagged
phase/control population mu with total mass one and immutable I.
The CAP population in LHP is allowed. Its raw field U is the SAME
function of physical (t,x,v); it is not evaluated under a substituted
state row. Let O=Z+G_tau be the exact independent joint phase copy,
with density p(o)>0, and let Pi_o be the posterior of the retained
physical phase, tag and control history given O=o. Put

    b(o)=E[I|O=o],       v_b=b(1-b),
    m(o)=E[U(t,Z)|O=o],  e(o)=b(o)-m(o).

The TSC range and moment bounds make these expectations finite. The
signed posterior error has the elementary bound

    int p|e| <= E_mu|I-U(t,Z)|.                       (RIC1)

Let k(w) be the actual even stable multiplier, with fixed bounds
lambda_*<=k<=Lambda_*. Choose the reference copy amplitude
0<A<lambda_*. Define

    a(o,w)=E[k(w)|o]-A>0,
    c(o,w)=Cov(I,k(w)|o)=v_b delta k(o,w),

where delta k is the difference of the two conditional tag rates.
The covariance formula remains valid when a tag posterior vanishes,
with the resulting c=0. In particular |c|<=C_(lambda_*,Lambda_*).
No regularity of k in the physical state or mark is being used.

Write, for velocity shifts at the OBSERVED phase,

    S_b(o,w)=b(o+(0,w))+b(o-(0,w))-2b(o),
    A_b(o,w)=b(o+(0,w))-b(o-(0,w)).

CBR's exact paired integrand is

    j(o,w)=c(o,w)S_b(o,w)
                -(a(o,w)/4)[S_b(o,w)^2+A_b(o,w)^2]. (RIC2)

Its integral against p(o)nu(dw)do is the genuine residual phase
current. The second, nonpositive term is retained whole below.

## 2. Physical receiving average versus shifted observed posterior

For a physical velocity increment w define

    H_w U(o)=E[U(t,Z+(0,w))|O=o],
    C_w U(o)=H_wU(o)+H_(-w)U(o)-2m(o)
             =E[delta_w^2 U(t,Z)|O=o].              (RIC3)

These are receiving values of the SAME field, averaged under the
incoming actual posterior. They are not equal to m(o+(0,w)).
The exact paired receiver/posterior commutator is

    K_U(o,w)=S_b(o,w)-C_wU(o).                       (RIC4)

To display its two sources, put

    B_w^U(o)=m(o+(0,w))-H_w U(o).

Then exactly

    K_U=B_w^U+B_(-w)^U+delta_w^2 e.                 (RIC5)

For example the first term in B_w^U is

    E[U(Z)k_tau(o+(0,w)-Z)]/p(o+(0,w)),

whereas its second is

    E[U(Z+(0,w))k_tau(o-Z)]/p(o).

Both the posterior prior and its normalizing density have changed.
Replacing the first by the second would be an unproved receiving-
law comparison, not an application of evenness or a kernel shift.

Only the PAIRED object in RIC4--5 is used in the stable integral.
Individual B_w terms need not be absolutely integrable at w=0 when
sigma>=1. The full paired integrals below are legitimate because
the copied posterior current is paid at positive tau and the
actual raw absolute second-difference integral is paid by LHP.

## 3. The raw-curvature contribution is paid without a copy loss

Substituting RIC4 into RIC2 gives the exact decomposition

    j=j_raw+j_rem,
    j_raw=c C_w U,
    j_rem=c K_U-(a/4)[S_b^2+A_b^2].                 (RIC6)

Conditional Jensen, the bounded actual coefficient interval, and
Fubini yield

    int p(o)int |j_raw(o,w)|nu(dw)do
       <=C E_mu int |delta_w^2 U(t,Z)|nu(dw).        (RIC7)

There is no factor tau^(-1), no observation score, and no comparison
of two physical path laws in RIC7. The coefficient c is left at
the actual incoming posterior; its bounded magnitude suffices.

In particular

    (j)_+ <= |j_raw|+(j_rem)_+.                     (RIC8)

For the rescaled LHP family on its late block, put
epsilon_alpha=D_alpha(3L), and use any fixed 0<theta_0<1 as the
risk regularization exponent (different from CAP's population
floor theta). Set

    eta_alpha=epsilon_alpha^(theta_0).

LHP9, RIC7 and the change from diagonal coordinates (t0,tau) to
(t=t0-tau,tau) give

    int_2^3 int_(tau0)^1
       [int p int |j_raw|nu]/[r_rho+eta_alpha]d tau dt0
       <=C epsilon_alpha/eta_alpha
       =C epsilon_alpha^(1-theta_0)->0.             (RIC9)

The rescaled physical interval lies in [1,3]. One may enlarge it
when applying the nonnegative LHP curvature budget. All physical
weights are the actual CAP weights; LHP9 supplies their uniform
bound. No source-survival budget has been transferred to a
different LSR component without its genuine normalization.

The raw posterior error in RIC1 is also O(epsilon_alpha) in the
same physical/time scope. In addition to LHP10's clipped error,
apply LHP3 to the true source future range overshoot, then use
LHP4 and compensation as in LHP8. This pays the weighted raw
error with the same factor 1+(T+C_Gamma)||f||_infinity.
That L1 smallness alone does not pay the derivatives delta^2 e
in RIC5. More importantly, K_U can remain nonzero when e=0.

## 4. The regularized pressure still forces a commutator debit

LHP's exact phase equation has, on the copy diagonal,

    d/dtau r_rho=T_rho+S_f,
    S_f/(r_rho+eta_alpha)<=f(tau)/theta.

The second inequality follows from LHP17 and r/(r+eta)<=1;
it also holds if S_f is negative. Consequently

    int_2^3 int_(tau0)^1
        T_rho/(r_rho+eta_alpha)d tau dt0
       >=theta_0 log(1/epsilon_alpha)-C-(1-theta)/theta.
                                                               (RIC10)

Here the same actual coarse endpoint strip has r>=c_*>0 and
the fine strip has integrated r<=C epsilon_alpha. Jensen gives
the displayed coefficient theta_0 because eta_alpha is larger
than epsilon_alpha. Every physical endpoint remains the one in
LHP23--25; no same-time replacement is made.

Combining RIC6--10 proves the following concrete necessary debit
for a sharp family, in the exact same actual CAP population:

    int_2^3 int_(tau0)^1
       [int p int (j_rem)_+ nu]/[r_rho+eta_alpha]d tau dt0
       >=theta_0 log(1/epsilon_alpha)-C-o(1).         (RIC11)

Thus the paid common-field curvature part cannot carry the required
pressure. A completion through this route must bound the paired
receiver/posterior commutator together with the retained negative
squares in j_rem, or find a signed time cancellation of that term.
RIC11 is an exact reduction, not that missing bound.

## 5. Perfect physical fidelity does not make K_U small instantaneously

The following static diagnostic keeps a COMMON field and a COMMON
state coefficient. It addresses an instantaneous inference only;
it is not an ancient sharp family or an actual TSC history with a
vanishing all-horizon budget.

Take balanced I, physical V=0, and physical X=x_I at two anchors.
Choose a smooth function 0<=U(x)<=1 with U(x_i)=i and independent
of v. Then at this actual initial prior

    I=U(X),  E|I-U|=0,  delta_w^2 U=0 for EVERY w.    (RIC12)

The same is true after ANY instantaneous velocity source. Yet for
some two anchors the joint kinetic copy posterior b(y,c) is not
constant in its copied velocity c, at some fixed y. The exact
nonfactorization argument in CBA5 proves this: if every pair had
a c-independent likelihood ratio, the joint copy density would
factor, contradicting its exponent int_0^tau|eta-r xi|^sigma dr.

For this example m=b, e=0, C_wU=0, and hence

    K_U=S_b.                                         (RIC13)

The entire second difference comes from the posterior change in
RIC5. It is not a small physical receiver error.

There is even a genuine POSITIVE paired current with fixed admissible
coefficients. Fix a copy amplitude A>0 and a delta>0. At the two
physical anchors first consider k_0=A and k_1=A+delta. Then c is
delta b(1-b), a=delta b, and elementary expansion gives

    j_0(o,w)=-(delta b(o)/2)
                         delta_w^2[(1-b(o))^2].      (RIC14)

At the fixed y where b varies with c, the bounded nonconstant
function (1-b)^2 cannot be convex on every velocity line. Thus
there exist c,w for which its displayed second difference is
strictly negative. At that point j_0>0. Positivity of the copy
density and continuity give a positive-measure region of positive
integrand. Now replace BOTH rates by k_i+epsilon, with one fixed
sufficiently small epsilon>0. The integrand changes by exactly
-(epsilon/4)(S_b^2+A_b^2), so it remains positive on a smaller
region. This gives a fixed strict structural interval

    A<lambda_*=A+epsilon<Lambda_*=A+epsilon+delta.

It is a COMMON smooth state coefficient: take

    k(x,v,w)=A+epsilon+delta U(x),                   (RIC15)

independent of v and w as a stable multiplier. Its values at the
two physical prior states are precisely the two rates used above.
There is no hidden tag in this coefficient beyond the common
physical state. The resulting even stable kinetic process is an
actual admissible law from that initial prior.

Consequently the instantaneous positive-current integral is strictly
positive although both quantities on the right of RIC12 are zero.
An inequality bounding that current solely by those instantaneous
raw-field quantities is false in this structural scope.

The loss has the full kinetic copy scale. Apply the exact kinetic
dilation to this fixed diagnostic: take anchors
x_i=tau^(1+1/sigma) xhat_i, V=0, and
U_tau(x)=Uhat(x/tau^(1+1/sigma)). The coefficient interval stays
fixed. The copied posterior is the same dimensionless function,
the Bayes risk is the same fixed positive number, and changing
w=tau^(1/sigma) what in the stable integral gives

    [int p_tau int (j_tau)_+nu]/r_tau =c_*/tau,
    c_*>0.                                          (RIC16)

Each example still has exactly zero instantaneous physical deficit
and velocity curvature. These changing-anchor diagnostics are not
substituted for the native unit-anchor sharp family. They show why
an inverse-copy-scale receiver/posterior commutator cannot simply
be removed by RIC1 or RIC7.

## 6. Scope and next concrete estimate

RIC7--11 gain beyond the generic 1/tau estimate on the part of the
CBR integrand that really is the common field's velocity curvature.
The exact remaining debit is j_rem, with the physical receiving
posterior and shifted observed posterior distinguished in RIC3--5.
The static common-state diagnostic establishes that their mismatch
is a real term even under perfect physical fidelity.

This does not exclude a SIGNED time-integrated estimate using the
transport equation, the ancient range control, or LSR's negative
birth/ancestry debits. Those temporal hypotheses are absent from
RIC12--16. The next executable action is therefore to test j_rem
in the complete D-directed phase balance, retaining those temporal
terms, rather than replace its receiving posterior by Pi_(o+w).
No such favorable integrated bound is proved here.

## Exact source ledger

- CBR, `../../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`.
- CBA, `commuting_velocity_source_copy_debit_and_log_age_balance.md`,
  `433611e7f5e6f5e249fb05c0f00d851a6d5d6f1a`.
- LHP, `long_history_aligned_cohort_budget_and_log_pressure.md`,
  `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
- LSR, `last_source_phase_ledger_and_birth_score_obstruction.md`,
  `89a711c10b1e2165f50444f0cc0445964bfe657a`.

The conditional-field decomposition and the common-state positive-current
diagnostic are derived here; their temporal limitations are explicit.
