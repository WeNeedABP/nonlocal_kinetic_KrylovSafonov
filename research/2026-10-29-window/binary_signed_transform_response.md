# A signed compensated transform sharpens original-law absolute response

Date: 2026-10-29. Author: /root/binary_current; direct signed-transform
argument suggested by /root and reconstructed here.
Status: proved auxiliary estimate; independent audit requested.
No physical law is changed. The unrestricted coefficient-current bridge
remains unpaid.

Dependencies:

- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25.
- PJV, binary_parabolic_jump_variation_budget.md,
  abb71e60278f78fb2d7e642a7d64b3fe0f08eadf.
- NBM, ../../near_binary_uniform_microscopic_copy_budget_20261027a.md,
  fb6d9edbeccc4dc30efbe578a274903e74ef5add.

Priority checks read in full: fast_reset_martingale_cancellation_20261027a.md
(71f57304c2bd5378126456a6d89845b277d12535) concerns the velocity/reset coupling,
not this signed colour transform. The saved sharp-martingale sign thinning
SMT (../2026-10-28-window/entropy_approximation_sharp_martingale_thinning.md,
cbf650921983414ad3e42c9a703d458b339f5169, and its audit
d34392c2b67b69a85c2902b7bbbef5e820950821) changes a finite channel's law and
pays an inward source. Here the original law is unchanged. NBM's already
paid microscopic auxiliary-copy current is not reclaimed.

## SAP1. The weighted absolute response theorem

Let M_t=U_alpha(t,Z_t) be the original true square-integrable martingale,
with I in {0,1} measurable initially. Let its physical jump measure be
mathcal N(dt,dw), with original predictable compensator k_t(w)nu(dw)dt.
Its jump at mark w is the literal receiving increment Delta_w U_alpha.
A continuous martingale part of M is allowed. Assume at the fixed terminal
time T that, for b=clip_[0,1] U_alpha,

    E|b(T,Z_T)-I|<=C_0 alpha,
    E dist(M_T,[0,1])^2<=C_0 alpha^2.                  (SAP1.1)

Let a_t(w) be any predictable mark weight, possibly depending on the
actual state and retained history, with

    |a_t(w)|<=A,
    int_0^T int |a_t(w)|^2 k_t(w)nu(dw)dt<=L           (SAP1.2)

almost surely, where A,L are deterministic and finite. There is NO
assumption that int |a| k nu is finite. Put ell_alpha=log(e/alpha).
Then

    E int_0^T int |a_t(w) Delta_w U_alpha|
                                      k_t(w)nu(dw)dt
       <=C alpha [sqrt(L ell_alpha)+A ell_alpha].     (SAP1.3)

The constant depends on C_0 and a fixed allowed small-alpha range, not
on the initial tag probabilities, prior concentration, mark cutoff,
or rate of the original jumps. If A=0 or L=0, the left side is zero.

## SAP2. Exact product identity without a thinning count

Define the predictable signed integrand

    g_t(w)=|a_t(w)| sign(Delta_w U_alpha(t,Z_(t-))),

with sign(0)=0, and the compensated L2 martingale

    N_t=int_0^t int g_s(w)[mathcal N(ds,dw)-k_s(w)nu(dw)ds].

The deterministic quadratic bound in SAP1.2 constructs this stochastic
integral even when its uncompensated first moment diverges. Its jumps
have absolute value at most A and its predictable bracket is at most L.
In particular E N_T^2<=L and E[N_T|F_0]=0.

The square-integrable martingale product formula gives exactly

    E[(M_T-I)N_T]
      =E[M,N]_T
      =E int_0^T int |a_t(w) Delta_w U_alpha| k_t(w)nu(dw)dt.
                                                               (SAP2.1)

There is no continuous covariation because N is a compensated jump
integral. The initial term vanishes since N_0=0 and I is initially
measurable. Absolute integrability of the right side already follows
from compensator Cauchy--Schwarz and the L2 brackets, so this is not a
formal identity between divergent expressions.

## SAP3. The rare terminal error pairs with a Bernstein martingale

For 0<theta<3/A the exponential jump formula and the bound |g|<=A give

    E exp(+/-theta N_T)
       <=exp[theta^2 L/(2(1-theta A/3))].             (SAP3.1)

One can derive this directly from
e^(theta x)-1-theta x<=theta^2 x^2/[2(1-theta A/3)]
for |x|<=A, and the compensated exponential supermartingale. Localize
first and use the deterministic bracket bound. Consequently

    E exp(theta|N_T|)
       <=2 exp[theta^2 L/(2(1-theta A/3))].

Write R=M_T-I=(b_T-I)+(M_T-b_T), and set chi=|b_T-I| in [0,1],
d=E chi. If d>0, the probability density chi/d has entropy at most
log(1/d), because chi<=1. The entropy variational inequality therefore
implies

    E[chi |N_T|]
      <=(d/theta)[log(2/d)+theta^2 L/(2(1-theta A/3))].

Choose theta of order min(sqrt(log(2/d)/L),1/A), with the obvious
interpretations when a parameter vanishes. This gives

    E[chi |N_T|]
      <=C d [sqrt(L log(e/d))+A log(e/d)].             (SAP3.2)

The case d=0 is zero. The functions d sqrt(log(e/d)) and d log(e/d)
are increasing on a fixed sufficiently small range, so d<=C_0 alpha
converts SAP3.2 to the corresponding right side of SAP1.3. The remaining
overshoot term is bounded by

    E[|M_T-b_T||N_T|]<=C alpha sqrt(L),

using SAP1.1 and E N_T^2<=L. It is absorbed since ell_alpha>=1.
Combine this with the exact nonnegative identity SAP2.1 to prove SAP1.3.

For a fixed finite L and A>0, retaining the Bennett form
E exp(+/-theta N_T)<=exp[(L/A^2)(e^(theta A)-1-theta A)]
gives the sharper familiar small-mass logarithm. For example choose
theta=A^(-1)log(1+A^2 log(2/d)/L); its numerator is at most twice
log(2/d). This yields an O(alpha log(e/alpha)/log log(e^e/alpha))
bound when L,A are fixed positive constants, in addition to the
O(alpha sqrt(L)) overshoot. This optional refinement is not needed below.

## SAP4. Full parabolic response and exact fixed-weight scope

Use PJV's weight W_tau(w)=min(1,|w|^2 tau^(-2/sigma)), first only for
tau=T-t>=h. Its SQUARED intensity obeys

    int W_tau(w)^2 k_t(w)nu(dw)<=C/tau,

so SAP1.3 applies with A=1 and L=C log(T/h). Choose the same
h_alpha=T exp[-2 sigma ell_alpha/alpha] as in PJV. SAP gives
C sqrt(alpha) ell_alpha on tau>=h_alpha. PJV4's exact sharp-modulus
calculation pays the remaining terminal layer by C alpha. Thus

    E int_0^T int W_(T-t)(w)|Delta_w U_alpha| k_t(w)nu(dw)dt
                  <=C sqrt(alpha) log(e/alpha).        (SAP4.1)

The PJV conclusions for bounded comparison rows and absolute centered
receiving differences inherit the same improved logarithm. The older
PJV proof remains valid; SAP is a separate strengthening.

For the FIXED critical weight omega_R=min(1,(|w|/R)^sigma), its squared
intensity is bounded deterministically by C T R^(-sigma). SAP therefore
improves the elementary O(sqrt(alpha)) bound to O(alpha log(e/alpha)),
or the fixed-budget Bennett refinement above. This is a new consequence
of exact martingality and the terminal rare-colour structure, as distinct
from the weaker exploratory thinning estimate corrected in PJV5.

## SAP5. Bounded readout tests and the remaining microscopic issue

For a bounded predictable field B_t(z), set
a_t(w)=B_t(Z_(t-)+(0,w))-B_t(Z_(t-)). If |B_t|<=B_0 and

    int |Delta_w B_t(z)|^2 k_t(w)nu(dw)<=C/(T-t)

pointwise in the actual histories/states, then on t<=T-h the exact
absolute crossvariation has bound

    E int_0^(T-h) int |Delta_w U_alpha Delta_w B_t| k_t(w)nu(dw)dt
      <=C alpha[sqrt(log(T/h) ell_alpha)+ell_alpha].   (SAP5.1)

This applies to bounded posterior readouts with the paid global copy
score bound, since their velocity Lipschitz scale is (T-t)^(-1/sigma).
An independent auxiliary copy can be adjoined to F_0; original
martingality remains valid and the same predictable transform applies.

At sigma>=1, the first-difference Holder tail alone need not pay the
remaining terminal layer: its radial exponent alpha+1-sigma may be
nonpositive. A separate averaged-posterior-risk argument, rather than
the deterministic budget in SAP1.2, is needed there. SAP5.1 by itself
does not silently fill that gap.

Finally, none of these product identities replaces a posterior
coefficient covariance by a field increment. They pay terms that
actually contain Delta U_alpha on the ORIGINAL law. The mixed
coefficient-revelation current and any new-law source transfer remain
separate obligations, as recorded in PJV6 and SCE6.
