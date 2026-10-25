# Cubic spatial crossing for the completed bounded-jump law

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary theorem, author checked; separate review
pending.** The estimate applies for every 0<sigma<2 to the explicit
completion in CCR1. It is not asserted for a full untruncated stable law
with an infinite second velocity moment, and it does not establish a
vanishing critical current defect.

Dependency: `completed_current_rigidity_interface_20261025.md`, CCR1,
frozen `4dbd7e759845b0249ad6e667d6fd61aacbfc5373` (CCR1 unchanged from
the version used for the derivation).

## CCD1 — Actual reference law and pair generator

Let (bar X,bar V) be CCR1's completed process: before the first jump
larger than R_* it retains the actual small increments, omits that large
jump, and thereafter follows free flight with the prejump velocity.
Initial velocities have a uniform finite second moment. Its velocity is
a square-integrable martingale and

    sup_(t<=T) E|bar V_t|^2 <= E|V_0|^2+C Lambda R_*^(2-sigma)T.

Take two independent copies, with their own live/dead histories, and set
D=bar X-bar Y, A=bar V-bar W. Their pair generator in A is the sum of
the two actual live generators. Each live generator has even increments
of magnitude at most R_* and upper density Lambda|w|^(-1-sigma); a dead
copy contributes zero. No positive ellipticity of the completed mixture
is assumed or used. Their transport is dD/dt=A.

Let phi_delta be any nonnegative smooth spatial kernel of total mass one,
and let Theta_delta'=2phi_delta, with |Theta_delta|<=1. In particular,
one may take a symmetric primitive with limits -1 and 1.

## CCD2 — A uniform cubic crossing estimate

The odd function h(A)=A|A| is C^(1,1), and h'=2|A| has Lipschitz constant
two. Thus for every A,w,

    |h(A+w)+h(A-w)-2h(A)|<=2w^2.

Consequently the actual pair collision satisfies

    |L_pair h(A)|<=C_sigma Lambda R_*^(2-sigma),   (CCD2.1)

uniformly in the two histories and A. This includes every live/dead
combination. Evenness is used to write the compensated generator as a
second difference; no pair symmetry in the original base variables is used.

Apply the actual stopped Dynkin identity to

    H_delta(D,A)=Theta_delta(D) A|A|.

Its transport part is 2phi_delta(D)|A|^3. Spatial cutoffs, a smooth
approximation of h with the same second-derivative bound, and stopping
at finite velocity and position levels give, with tau_n increasing to T,

    2 E integral_0^(tau_n) phi_delta(D_t)|A_t|^3 dt
      =E H_delta(D_(tau_n),A_(tau_n))-E H_delta(D_0,A_0)
           -E integral_0^(tau_n) Theta_delta(D_t)L_pair h(A_t)dt. (CCD2.2)

The positive transport integrand permits Fatou. The collision term is
bounded by CCD2.1. The stopped terminal terms are bounded in absolute
expectation by E|A_(tau_n)|^2, uniformly controlled by the stopped
martingale second-moment identity. Thus an endpoint uniform-integrability
or exact unlocalized Dynkin equality is unnecessary: the upper bound
passes directly by Fatou, also for square-integrable initial velocities.

It follows that, uniformly in delta,

    E integral_0^T phi_delta(bar X_t-bar Y_t)
                    |bar V_t-bar W_t|^3 dt
       <=C[E|V_0|^2+Lambda R_*^(2-sigma)T].        (CCD2.3)

The constant absorbs harmless absolute factors. The same argument applies
up to any additional stopping time of the pair, including its terminal
overshoot; the full completed process remains the process being tested.
Restricting the nonnegative integral to histories on which both copies
are still live therefore bounds the original surviving product law.
There is no false replacement of a killed law by a conditionally normalized
or independently restarted population.

## CCD3 — Gaussian posterior version and limitation

Let bar mu_t be the completed probability law and smooth it spatially by
G_a. If m_a is its spatial density and pi_(t,a,x) its velocity posterior,
the exact Gaussian product identity gives

    integral m_a(x)^2 E_(pi tensor pi)|V-W|^3 dx
       =double_integral G_(2a)(y-z)|v-w|^3
                              dbar mu_t(y,v)dbar mu_t(z,w).

Taking phi_delta=G_(2a) in CCD2.3 yields a uniform physical-time bound
for this cubic posterior interaction, for every a>0. No third endpoint
moment was needed for the cubic transport term itself; its primitive is
quadratic in velocity.

This extends the available pair moment to the cubic power for the
completed reference, whose endpoint moments differ from the full stable
law. Uniform boundedness of a cubic trace is not its vanishing as a tends
to zero. In particular it does not justify the current Leibniz rule in
CCR4, isolate a singular component of a transport equation, or prove
projected uniform integrability.
