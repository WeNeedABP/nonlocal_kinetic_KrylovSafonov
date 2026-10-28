# Angular reference plus a square-Dini remainder on the actual law

Date: 2026-10-28. Author: `/root/entropy_approximation`; the posterior
splitting was independently reconstructed by `/root`.
Status: complete auxiliary candidate; fresh independent audit requested.
This combines the inherited radius-independent angular entropy theorem
with the audited actual square-Dini remainder estimate.

Inputs read in full: `angular_entropy.md` (AE), current source
`afbb41377b07fb255b50a9f6ea2f25b41e82cfcc`, including the audited AE4--AE5
argument; and `entropy_approximation_square_dini.md` (EAD), with its
independent audit. The older angular audit is `angular_audit.md`, source
`c4560d6a4d86244798ea656d32cccffdffa9fd01`, as recorded in AE.
The new proof below checks that BOTH payments use one common smoother
and the SAME actual prior; no generator or law is replaced.

## ARE1. Entropy statement

Let an actual conservative kinetic semimartingale have X'=V, zero symmetric
truncation velocity drift, no continuous velocity martingale, and predictable
even multiplier k_t(w) in [lambda_0,Lambda_0]. Suppose

    k_t(w)=A_t(w/|w|)+d(t,w)+r_t(w),                    (ARE1.1)

where A_t(theta) is a predictable measurable even angular field with one
uniform bound |A_t(theta)|<=C_A, independent of jump RADIUS. The function
d(t,w) is deterministic, measurable, even and uniformly bounded; it may
depend arbitrarily on physical time and increment. Assume

    E_R=E int_0^T int |r_t(w)|^2
                  min(1,|w|^sigma)nu_sigma(dw)dt<infinity. (ARE1.2)

The actual phase-spacetime occupation has a density rho, with

    int_0^T int rho log_+rho <=C(1+T+E_R).               (ARE1.3)

Constants depend on the stable parameters, C_A, the bound for d, and
the usual fixed-horizon integrability data. It suffices here to retain
the finite initial beta-moment assumption of EAD; all applications below
condition to a compact initial phase box. The full actual k, rather than
the angular summand, provides the positive ellipticity in the entropy
pair inequality. No sign assumption on the separate remainder is made.

Predictable history dependence is handled by conditional averaging under
the actual one-time phase law, exactly as in RCE2. The angular reference
remains radius independent after that averaging, and Jensen only reduces
(ARE1.2). The proof may therefore be written with state-dependent Borel
A(t,z,theta), r(t,z,w), while using the original actual phase measures.

## ARE2. Use the ANGULAR triangular smoother throughout

Use AE's triangular convolution S_h, not a replacement convolution from
another proof. Its constant reference parameter is chosen from the FULL
ellipticity lower bound, for example c=lambda_0/2. At fixed physical
time t put

    p_h=S_h rho_t,
    B_(w,h)=S_h[(k(.,w)-c)rho_t]/p_h,
    B_(theta,h)^ang=S_h[(A(.,theta)-c)rho_t]/p_h,
    R_(w,h)=S_h[r(.,w)rho_t]/p_h.

The exact identity is

    B_(w,h)=B_(theta,h)^ang+d(t,w)+R_(w,h),
    theta=w/|w|.                                       (ARE2.1)

For a vertical displacement L_0w=(0,w), d(t,w) is a constant with
respect to the observation point. Its posterior displacement is ZERO.
Consequently

    |Delta_(L_0w) B_(w,h)|^2
       <=2|Delta_(L_0w) B_(theta,h)^ang|^2
                                     +2|Delta_(L_0w) R_(w,h)|^2.
                                                               (ARE2.2)

The scalar entropy pair inequality used in AE5 applies to the full
B_(w,h), because k-c lies between lambda_0/2 and Lambda_0-c. Its physical
entropy equation has the same isotropic commutator and positive auxiliary
dissipation as AE5, with coefficient-error term a fixed multiple of

    int nu_sigma(dw) int min(p_h(z),p_h(z+L_0w))
                              |Delta_(L_0w)B_(w,h)|^2 dz.
                                                               (ARE2.3)

At each fixed h>0 all these weak forward and entropy identities are
justified as in AE5: bounded coefficient labels, L1 second derivatives
of the convolution kernel for small jumps, and bounded-label L1 norms
for large jumps give an integrable generator. The angular/residual split
is applied only to the coefficient ERROR after this exact full-kernel
identity, so it does not discard a sign-indefinite generator contribution.

## ARE3. The angular contribution has one cross-scale variance

For every fixed theta and physical time, the angular label A(.,theta)-c
is independent of jump radius. AE4 therefore gives

    int_0^1 N_theta(p_h,B_(theta,h)^ang)dh<=C C_A'^2,     (ARE3.1)

where C_A' depends only on C_A and c. If the label is signed, shift it
by a constant into a bounded nonnegative interval before applying AE4;
posterior displacements and N_theta do not change. The sphere has finite
measure, so integrating (ARE3.1) over theta bounds the full angular term
in (ARE2.3) by a structural constant.

The inherited AE4 proof uses the SAME triangular smoother for every
radius. Short jumps are paid by its local density ratio and ordinary
variance dissipation. Long jumps compare S_h with S_(4 times 2^(j sigma)h);
common-observation overlap bounds the displacement by the drop of one
monotone posterior variance. The logarithmic h integral telescopes, and
sum_j 2^(-j sigma)(1+j) is finite. No instantaneous arbitrary-direction
comparison is assumed; AE3 explicitly rules out that stronger shortcut.

## ARE4. The remainder estimate uses that same smoother's vertical score

AE4.2 gives the vertical logarithmic score

    |grad_v g_h|<=C h^(-1/sigma)g_h                      (ARE4.1)

for the triangular smoothing density, through its extracted constant
kinetic stable component. This is exactly the only smoothing-specific
input in EAD3's posterior-translation lemma. Therefore for each fixed
physical time and increment w, applied to the REAL label r(.,w),

    int min(p_h(z),p_h(z+L_0w))
                         |Delta_(L_0w)R_(w,h)|^2 dz
       <=C min(1,|w|^2 h^(-2/sigma))
                                  int |r(z,w)|^2 rho_t(dz). (ARE4.2)

For precision, conditional differentiation expresses grad R as the
posterior covariance of r with the bounded score. Cauchy--Schwarz pays
its squared gradient by h^(-2/sigma) times the ORIGINAL label second
moment. Integrating a displacement shorter than h^(1/sigma) uses the
same local density ratio; longer displacements use conditional Jensen
and translation, costing only the original second moment. This is the
full EAD3 argument and applies to signed labels. No angular regularity
or regularity of r in its increment parameter is used.

For every 0<sigma<2,

    int_0^1 min(1,|w|^2 h^(-2/sigma))dh
                                <=C_sigma min(1,|w|^sigma). (ARE4.3)

For |w|<1 split at h=|w|^sigma; for |w|>=1 the integral is at most
one. Tonelli in h,w,t then bounds the integrated residual error by
C E_R, exactly (ARE1.2).

## ARE5. Close the actual entropy rectangle

Insert (ARE3.1) and (ARE4.2)--(ARE4.3) into (ARE2.2)--(ARE2.3). The
coefficient-error integral over t in (0,T), h in (epsilon,1), and all
increments is at most C(T+E_R), uniformly in epsilon>0.

All remaining terms are precisely those in AE5's already audited
physical-time/smoothing-scale entropy rectangle. The initial smoothed
entropy is integrable in h; the h=1 entropy has a uniform bound; the
positive auxiliary entropy dissipation bounds the smoothing derivative.
The lower physical-time entropy edge is paid as in AE5 (or by EAD's
finite-moment regularization for the usual rho log rho form). Hence

    int_0^T int p_epsilon log_+p_epsilon
                                      <=C(1+T+E_R).

The approximate-identity and convex lower-semicontinuity passage gives
(ARE1.3), including absolute continuity of the ACTUAL phase occupation.
This proof does not ask the angular reference and remainder to define
separate elliptic processes. Positivity was used only for the full k.

## ARE6. Conditional-restart communication for angular row budgets

Suppose now that |A_t(theta)|<=C_A and the remainder has the UNIFORM
GLOBAL row bound

    int |r_t(w)|^2 |w|^(-d)dw<=B                        (ARE6.1)

pathwise for almost every time. Then the nontrivial spatial label
I=chi(t,X_t) is impossible, under exactly the actual-law conventions
of RCE.

Here are the changes needed in its proof. After conditioning on any
positive event in F_s at a deterministic time s, the original bounds
still hold. Conditional averaging given current phase gives
bar A(t,z,theta)=E[A_t(theta)|Z_t=z] with the same angular bound, and
bar r with global logarithmic L2 norm at most sqrt(B) by Bochner Jensen.
The deterministic d(t,w) remains deterministic. ARE1--ARE5 therefore
give the same conditional occupation entropy, with E_R<=B times the
normalized time horizon.

Under kinetic dilation w->r w, the direction theta is unchanged, the
angular bound stays C_A, the deterministic correction becomes d(s+r^sigma
u,rw) with the same sup bound, and the remainder's logarithmic norm
is invariant. Thus the normalized conditional entropy constant is uniform
at every small density cylinder and independent of the rarity of the
initial F_s event. RCE3's confinement estimate, RCE4's kinetic Lebesgue
density cylinder and TFS entrance event now give the same contradiction.
No stopping-time entropy theorem, time-erased occupation, or common
Markov kernel is inserted.

For the actual LSP residual law take d(w)=-J(w)/nu_sigma(w). This is
bounded and deterministic, so it contributes ZERO posterior displacement
in ARE2.1 and no remainder cost. The full residual kernel is still between
lambda/2 and Lambda. An original angular reference A_t(theta) in
[lambda,Lambda] and global row budget B therefore remain within this
communication theorem after the testing-channel removal.

This establishes the exact analytic input needed for an angularly
optimized row-window compactness argument. It does not establish that
arbitrary radial oscillations have finite or uniformly local square
budget, and it does not resolve the unrestricted target.
