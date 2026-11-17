# Independent audit: Gaussian observation posterior floor and pressure

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to GOL27 version 1.

Reviewed complete source:
`../notes/joint_current_gaussian_posterior_covariance_and_output_logs.md`,
Git blob **68924e484bdf5e6ffd40da854d269623f7288112**.

This checks the true-last-reset Gram argument, its use of the terminal
posterior solely to compare an incoming marginal, the two-color Bessel
split, and the integrated logarithmic estimates. It does not establish
a complete Gaussian risk clock or a no-segregation conclusion.

## 1. Same Gaussian cohort and output integrability

The natural law is the GSN/GLG Gaussian product cohort, with its original
I and S, full natural row, and genuine constant eta channel. Its maximal
velocity exponential moment is used only at an exponent BELOW a. Since
the artificial observation Z is independent Gaussian, a sufficiently
small c_0 gives

    E exp(c_0[V_*^2+|Z|^2])<infinity

uniformly in the original birth record and its actual mixture. The
identity `int rho M=e+E exp(c_0 U)` is therefore exact. The finite
M_i and M estimates are asserted almost everywhere in the appropriate
copied density; no uniform bound at every output is substituted.

## 2. The terminal event only bounds an incoming marginal

At a fixed output and color, write ell_i=1+log M_i and
delta=c_1 epsilon/ell_i. Conditional exponential Markov gives
`P_(i,y)(U>C_0 ell_i)<=M_i exp(-c_0 C_0 ell_i)`, so a fixed large
C_0 makes the retained probability at least 3/4. On this event

    |Z| |D_s|/epsilon
       <=(delta/epsilon)|Z|V_*<=C c_1,
    |D_s|^2/epsilon^2<=C c_1^2/ell_i.

These are the two terms in the exact Gaussian ratio GOL5. The sign
of that ratio is correct because
`y-PX_s=epsilon Z+P(X_t-X_s)`. Also the retained event implies
`|y-PX_s|<=C epsilon sqrt(ell_i)`.

Multiplying the kernel-ratio lower bound by the endpoint kernel and
integrating the retained terminal-posterior event therefore proves
GOL6. The right side is a lower bound on an ordinary incoming marginal.
The future event U<=C_0 ell_i is NOT inserted into the subsequent reset
law. The actual reset gate is only the displayed deterministic-output
condition on X_s, and is measurable at the incoming time. This removes
the potentially invalid future-survival selection from the argument.

The deterministic interval length delta depends on the fixed output
and the already defined law, which is legitimate in a pointwise
conditional covariance estimate. It is not an adaptive path selection.
The common age buffer puts the entire interval after every original
birth in the unchanged S mixture.

## 3. Last reset and the full compact receiving Gram

For the true constant-rate flag, the last-reset identity has factor
`a_* ds exp[-a_*(t-s)]` and the residual continuation with no later
flag. Its incoming history law is the ordinary one. The residual
generator retains the drift subtraction needed when removing the
finite eta channel; all other marks, including exit overshoots, remain.

On fresh velocities in B_1, stop at the actual exit from B_2. Compact
sender bounds on the full drift and full bracket give

    E sup |V_(u wedge exit)-v_0|^2<=C(t-s),
    P(exit<=t)<=C(t-s).

The loss of the base quadratic `(A+b.v_0)^2` on exit costs
`C(t-s)(A^2+|b|^2)`, while the stopped increment term costs
`C(t-s)|b|^2`. The eta measure restricted to B_1 has a fixed positive
affine Gram matrix. A sufficiently small structural delta_0 absorbs
both losses, proving GOL7 with its complete A and b dependence.

On the retained actual post-reset path, position moves by at most
2delta. The incoming gate from GOL6 bounds its normalized distance
to y by C sqrt(ell_i), so the endpoint-to-incoming Gaussian likelihood
ratio is bounded below by a fixed positive constant. This lower
kernel bound is passed through the NONNEGATIVE quadratic loss before
using GOL7. Integration over the last-reset window gives a factor
delta rho_i(t,y), exactly as claimed.

Substituting A=-b.mu_i in GOL3 yields

    b^T Sigma_i b>=c epsilon/ell_i
                                   [|b|^2+(b.mu_i)^2],

which is the stronger matrix form GOL4. No density of the physical
phase law or derivative of a stochastic flow is used.

## 4. Mixture floor and conditional residual moments

A color of posterior mass at least 1/2 has M_i<=2M. Retaining only
that positive covariance contribution proves GOL8. This proofwise
choice neither reveals a color to the observer nor changes the
affine minimization.

The usual original-bit algebra gives
`R_y=r tau` and `b^T W b=r tau(1-tau)<=R_y`. Thus GOL10 follows
with one factor epsilon^-1 and one logarithmic factor.

Conditional exponential Markov gives every fixed velocity moment
as a power of 1+log M. The centered per-color sum is controlled by
the unconditional conditional moment, by Jensen in each color before
mixing. No inverse rare-color mass is needed in GOL11.

For the fourth residual, the binary term is at most C r tau=C R_y.
The slope term is at most

    C |b|^4 E_y|V-mu_I|^4
       <=C epsilon^-2 R_y^2[1+log(2M)]^4.

This reconstructs GOL12 without treating the affine residual as bounded.

## 5. Weighted Bessel split and output logarithms

For every square-integrable vector U and A=V-mu,

    |E_y[U tensor A]Sigma^-1/2|^2<=E_y|U|^2.

Apply this separately to the binary and slope parts of the SAME
original-color residual. In the binary term, its variance weights
are r times the opposite color probabilities. The individual
second moments cost `1+log(M/pi_i)`. Summing those logarithms costs
at most `1+log(M/r)`. Since tau^2 r<=R_y and R_y<=r, GOL13 follows.

For the slope term, Cauchy--Schwarz uses the summed centered fourth
moment and the fourth moment of A. Its cost is
`C|b|^2[1+log M]^2`, which together with GOL10 proves GOL14.
The full tensor is the sum of those two parts, with a harmless
constant from the squared norm. The projection P only contracts
the relevant norm.

The integrated bound GOL15 uses BOTH facts `0<=R_y<=1/4` and
`int rho M<=C_H`. Split log M at log(C_H/R), bound the lower part
by its supremum times R, and integrate the exponential upper tail
with R_y<=1/4. This gives the stated R times logarithmic power.
Concavity of `-r log r` pays the separate R_y log(1/R_y) term.
The resulting pressure is therefore

    calP<=C(1+epsilon^-1)R[1+log(C_H/R)]^3.

For GOL17 one may use R_y^2<=R_y/4 before GOL15 with k=4. The
source correctly retains an R, rather than an unsupported R^2,
in that integrated fourth-residual estimate.

## 6. The remaining force and noise claims are appropriately limited

At a fixed copied output, physical collisions do not change rho or
the posterior bit probability p. Differentiating the original-bit
affine optimum gives

    -R_t|collision=2 b.c_t-b^T Sigma_t b
                  =2 E_y[e b.m]-E_y[b^T Gamma b].

The source retains this COMPLETE expression. It does not bound the
unbounded Gaussian sector factor linearly by a structural constant.
The observation heat derivative is a nonnegative refitted gradient
energy, but no sign or closing consequence beyond that identity is
asserted. The cubic logarithmic pressure modulus is not Osgood at
zero, and the note states that limitation explicitly.

Dependencies are the source versions listed in GOL, including the
previously audited GLG27, GSN27, GAC27 and GEL27 v2. The PJD Bessel
algebra was reconstructed here with the new Gaussian output weights;
no Student conditional comparison or tail factor was imported.

The audited result is an actual Gaussian observation covariance
floor and integrated pressure/fourth-moment estimate. The joint
physical-force payment, the zero-width boundary, and the general
two-color communication problem remain open.
