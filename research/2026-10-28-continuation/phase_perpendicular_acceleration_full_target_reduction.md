# Perpendicular acceleration can encode unrestricted physical time

Date: 2026-10-28. Authors: `/root` and `/root/lph_audit`, who
independently identified this boundary of the parallel-acceleration class.
Status: complete conditional reduction; independent audit requested.
It is not a counterexample to the target or to a perpendicular-force
estimate. It shows that a uniform such extension contains the full
unrestricted one-dimensional problem.

## PAF1. Precise implication

Let sigma=2s in (0,2), and fix one-dimensional stable constants
0<lambda<=Lambda. Put

    c_sigma=integral_R (1+z^2)^(-(2+sigma)/2) dz.

Suppose the COMPLETE exact target estimate in dimension two, with
stable constants lambda/c_sigma,Lambda/c_sigma, holds uniformly in
N>=1 and all Borel coefficients of the form

    k_N(t,x,v,w)=kappa_N(x_1,v_1,v_2+Nt,w).          (PAF1.1)

Then the COMPLETE unrestricted target estimate holds in dimension one
with structural constants depending only on s,lambda,Lambda.

The spatial phase gradient in (PAF1.1) is e_1, whereas its constant
accelerated-velocity direction is e_2. The coefficient has no separate
physical-time argument, but a large perpendicular acceleration supplies
an approximate time coordinate. This is distinct from the aligned
quadratic class with phase `x_1+a t+q t^2/2` and accelerated velocity
`v_1+qt`.

## PAF2. Exact kernel construction and residual

By the independently audited LAR reduction,
`phase_pencil_lipschitz_amplitude_reduction.md`, source
`3eff0f0e04d5e4cc4e589cece157b439af17d12e`, it suffices to prove the
one-dimensional estimate for each localized globally phase-classical
g solving its equation with a globally base-Lipschitz amplitude

    a(t,x,v,u) in [lambda,Lambda],
    a(t,x,v,u)=a(t,x,v,-u),

and bounded source h. The finite Lipschitz constant L_a and the
individual global receiving Hessian bound H_g may be arbitrarily
large. LAR extends the amplitude in time as well as x,v, so the
following small excursions beyond the unit time interval are permitted.

Define

    kappa_N(Y,U_1,U_2,(w_1,w_2))
       =c_sigma^(-1) a(U_2/N,Y,U_1,w_1)
                             |(w_1,w_2)|^(-2-sigma),
    F(t,x_1,x_2,v_1,v_2)=g(t,x_1,v_1).              (PAF2.1)

At w_1=0 choose any allowed amplitude; that hyperplane is irrelevant
to integration. The new kernel is Borel, increment-even, and has the
stated two-dimensional stable constants uniformly in N. At a physical
equation base,

    U_2/N=(v_2+Nt)/N=t+v_2/N.

Integrating w_2 gives exactly

    integral_R |(w_1,w_2)|^(-2-sigma) dw_2
                         =c_sigma |w_1|^(-1-sigma).

Thus the two-dimensional collision operator on F is the original
one-dimensional operator, except that the amplitude's time argument
is shifted from t to t+v_2/N. The function g and its transport are
evaluated at the ORIGINAL physical time t. Since |v_2|<=1 in Q_2,
the uniform Lipschitz bound and the centered second difference yield

    ||T F-I_(k_N)F-h(t,x_1,v_1)||_(L-infinity(Q_2))
                       <=(C L_a/N)(||g||_infinity+H_g). (PAF2.2)

For small w_1 use H_g|w_1|^2; for large w_1 use boundedness. This
proves absolute integrability of the symmetric expression and the
displayed bound for every 0<sigma<2. No convergence of arbitrary
Borel amplitudes under shifted arguments is asserted: the individual
amplitude has already been selected by LAR.

## PAF3. Remove the approximation parameters and retain exact scope

Apply the hypothetical estimate to the SAME lifted function F for
every N. Its supremum norm equals that of g, and its source norm is
at most the original source norm plus (PAF2.2). Restrict the interior
Holder norm to x_2=v_2=0, obtaining the whole one-dimensional target
interior isometrically. Send N to infinity for this fixed g,a. The
individual Lipschitz and Hessian constants disappear, giving a
structural estimate for LAR's sufficient regular-amplitude class.
LAR's paid localization and patch covering then give the complete
unrestricted one-dimensional theorem, including rough exterior values
and arbitrary Borel original amplitudes.

Consequently the aligned-acceleration result cannot be summarized as
a theorem uniform over arbitrary acceleration directions without a
new argument resolving this embedded unrestricted problem. The present
reduction neither denies such a theorem nor provides its missing proof.
