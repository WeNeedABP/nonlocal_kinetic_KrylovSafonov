# Independent audit of the Bessel--Yukawa source and transport payment

Date: 2026-11-09 UTC. Reviewer: `/root/cohort_decoder`.
Candidate: `notes/bessel_yukawa_source_resolvent_and_transport_payment.md`.
Frozen candidate blob: `4ec4e2dfd23f58af13e4a592c70788a2d14cee0d`.

**NO_GAP_FOUND in the stated kernel, actual-law, resolvent and
finite-floor transport scope.** The remaining critical collision
clock is explicitly unpaid. This audit does not promote the result
to a communication estimate or a resolution of the original target.

The complete candidate was read and reconstructed. The complete CSP
note, `critical_smooth_source_projective_native_law.md`, frozen
`b23244dc5c1cf244dd4b8c84efc73e8c115f9217`, and the complete LAR note,
`positive_laplace_angular_receiving_refit.md`, frozen
`172a5475a8568ade81dfd2e820f3d086007c6761`, were also read for this
audit. I authored the cited STP commutator note and rechecked its
source/complete-row convention here.

## 1. Positive kernels, exact constants, and all-dimensional domination

The Gaussian density in BYR2 has characteristic function
exp(-H^2 t|xi|^2). Integration against the Gamma(m,1) density
therefore gives exactly (1+H^2|xi|^2)^(-m). Both p_(m,H) and
Gamma_H are even positive probability densities. The Gamma mixing
variable has every positive moment, so both kernels have every
finite absolute moment. Possible divergence of Gamma_H at zero in
dimension at least two is harmless for its integrability and for
all the stated source constructions.

Differentiating the Fourier transform gives

    Fourier[w_j p_(m,H)]
        =-2mH^2 i xi_j (1+H^2|xi|^2)^(-m-1).

Thus the sign and factor 2m in the flux identity are correct.
Differentiating in H gives

    H partial_H p_(m,H)=2m(p_(m+1,H)-p_(m,H)),

also with the stated sign. The first identity in BYR3 is a genuine
probability convolution, not an inferred ratio of characteristic
functions with unverified positivity.

I checked the relative derivative proof without a tail asymptotic.
With I_b as defined in the candidate, integration of the derivative
of t^b exp(-t-r^2/(4t)) gives

    I_(b+1)=b I_b+(r^2/4)I_(b-1).

For the inequality r I_(b-1)<=2I_b, use this recurrence at b-1
and Cauchy--Schwarz in the form
I_(b-1)^2<=I_b I_(b-2). If x=I_b/I_(b-1), this yields

    x^2 >= (b-1)x+r^2/4,

so x>=r/2 for b>1. The separate recurrence gives
I_b<=I_(b+1)/b when b>0. An order-j Cartesian derivative has
terms bounded by r^(j-2l) I_(a-j+l). Repeated use of the first
inequality raises the index to a-l, and the second raises it to a.
Every required index is admissible because a=m-d/2>4>=j. The
same integrable powers justify differentiation at zero. This proves
BYR4 through the stated order in every dimension.

For the stable domination, put y=|w|/sqrt(t) at H=1. Then

    |w|^(d+sigma) t^(-d/2) exp(-|w|^2/(4t))
       =t^(sigma/2)y^(d+sigma)exp(-y^2/4)
       <=C t^(sigma/2).

Its exponential Gamma integral is finite. Scaling gives precisely
Gamma_H(w)<=C H^sigma nu(w), including the full receiving tail
and every nonzero w. No first moment of a physical incoming law
is required. The same argument works with any fixed positive
Gamma shape. Constants may depend on the chosen finite m.

## 2. The resolvent identity pays both directions of refit

Write beta=G_1/G and b=P_1/P. The exact perspective expansion is

    E(P)=int[2 beta P_1-beta^2 P]+int P(b-beta)^2.

Substituting P_i=G_i-H^2 Delta_v G_i, and integrating by parts,
the Laplacian part is

    -H^2 int[2 beta Delta G_1-beta^2 Delta G]
                  =2H^2 int G|grad beta|^2.

Indeed G_1=beta G cancels the terms containing Delta beta after
the integration by parts. The sign is positive. The resulting
E(P)-E(G) equals r_G-r_P because both color masses are conserved.
This proves the second formula in BYR8 with coefficient 2H^2.

For the first formula, under the joint incoming law the conditional
mean of the tag is b(z). Averaging the squared prediction error
at z+(0,w), with independent Gamma_H mark w, therefore gives

    Err_G(b)=r_P+int P(z)int Gamma_H(w)
                                  (b(z+w)-b(z))^2dw dz.

The same error is r_G+R_G by conditional orthogonality at the
receiving observation. Combining these two statements proves

    D_H=2H^2 int G|grad_v beta|^2+R_P+R_G.

In particular neither of the two differently weighted refits is
being silently replaced by the other. The proof needs no common
posterior at the incoming and receiving observations. Relative
velocity derivative bounds, finite population masses and bounded
posteriors justify the cutoff integrations. They also bound the
displayed Fisher integral at each positive H.

## 3. Transport sign and its quantitative payment

The actual vertical-convolution commutator is M=-2mH^2 grad_v G.
Substitution into STP's information flux gives

    W_m=4mH^2 int[G grad_v beta+(beta-b)grad_v G].grad_x b.

The sign is consistent with the observed forward equation having
+div_x M. The global L1 bound on M follows from the finite first
moment of p_(m,H); it does not assert a first moment of vP.
The inherited spatial transport cutoffs are still necessary.

The first factor in Cauchy--Schwarz is bounded by

    int G|grad_v beta+(beta-b)grad_v log G|^2
       <=2 int G|grad_v beta|^2+C_m H^(-2)R_G
       <=C_m H^(-2)D_H.

This proves |W_m|<=C_m H sqrt(D_H F_x^G). It uses exactly
the Fisher and the G-weighted refit furnished by the resolvent.
Young's inequality then proves BYR14 with an arbitrary positive
coefficient a. Direct integration by parts also reproduces both
terms and signs in BYR15; dropping either one would not be valid.

Given the stated inherited copy score, the posterior formula gives
|grad_x b|<=2C_x tau^(-1-1/sigma)b(1-b). For each color i,

    b^2(1-b)^2 <= (i-b)^2.

Multiplying this inequality by G_i and summing proves BYR17 with
the genuine receiving error Err_G(b). Thus the appearance of
r_P+D_H, rather than just r_P, is necessary and correct. No score
propagation along an actual positive-age descendant is used.

## 4. One physical law, its actual source, and the changing observation

On each strict diagonal prefix, h=f Gamma_H is a true subchannel
of the original TSC row when c_s is chosen sufficiently small.
Its count under the old law has deterministic rate f. The density
2^N exp(-int f) is a true finite-prefix martingale and doubles
that flagged channel. Under the changed law the flag rate is 2f;
thinning its flags with probability one half identifies the ADDED
channel of rate f. It is that added channel, not the full flag
count, which occurs in the source term of BYR20.

The finite-prefix laws are consistent, preserve the initial tag
masses, and have the uniform even stable-comparable row k+h/nu.
CSP's terminal argument therefore applies: large physical jumps
are finite on the finite horizon, and the compensated small-jump
martingale has bounded quadratic variation and a terminal limit.
The infinitely many source flags near the terminal time cause no
artificial terminal phase jump. A terminal likelihood or terminal
equivalence with the old law is not needed or asserted.

Under each strict-prefix law the added raw drift is the exact
even pairing in the candidate. Its absolute value is at most
(C c_s/2) times the full native absolute-curvature clock. Taking
c_s within the old TSC margin preserves a decreasing native
compensator and a positive curvature margin. The direct stable
moment/range proof, not a transfer by the terminal likelihood,
then supplies the native terminal budgets. This keeps the original
continuous field and every true receiving tail.

At fixed L the original-row collision term, physical source,
observation transport and scale derivative are separate. The
physical source changes E(P) by -fD_H. By BYR3 the derivative
partial_H E(P) at fixed input is -2mD_H/H. Since
D=partial_t-partial_tau, its explicit scale contribution is
+2mH'D_H/H. This confirms BYR20 exactly. In the complete-row
convention the source is already included; adding it again would
be wrong. There is no earlier-history derivative at fixed L.

For H=epsilon tau^(1/sigma), a_m=2m/(sigma tau).
Choosing epsilon with a_m<=f/2 leaves a_eff>=f/2. BYR14 first
retains at least fD_H/4. The spatial-score remainder has coefficient
at most C_(m,c_s)epsilon^(sigma+2)/tau on both r_P and D_H.
The stated additional smallness condition makes its D_H part at
most fD_H/8, leaving the advertised -fD_H/8. These constants are
fixed before alpha tends to zero; no uniformity in m is asserted.

## 5. Remaining collision and face scope

LAR's representation uses relative observation derivatives and
bounded-shift moderation, both proved here for p_(m,H). Its full
outer remainder, the color-dependent receiving rows and its
constant stable negative square are therefore retained in BYR24.
The receiving representation is not substituted for the actual
physical source law. In particular its finite activity is not a
new physical likelihood or a transition-density assertion.

The coarse cutoff preserves the old coarse population. A common
additional Bessel observation cannot decrease the Bayes risk,
so the fixed coarse floor persists. For fixed alpha and finitely
many m, the terminal phase limit and H(tau)->0 give the genuine
moving fine-strip predictor limit, with O(alpha) native error.
This argument uses only the measurable diagonal family from CSP,
and does not identify laws from distinct values of L.

The finite observation ladder retains every listed level; it does
not discard a face at an infinite upper index. Finally, the positive
LAR coefficient remains C epsilon^(-sigma)/tau, and even the small
transport remainder has a nonintegrable 1/tau clock. Neither one
is eliminated by the terminal native error or by the smallness of
epsilon. The stated unresolved original-current obligation is
therefore the correct boundary of this auxiliary result.
