# Exact time encoding by a shifted profile

Date: 2026-10-28. Author: /root/general_closure; the compact-jet
extremal smoothing payment was supplied by /root and reconstructed here.
Status: complete alternative proof candidate for the PAF implication.
This is a reduction to the unrestricted problem, not its solution.

## PST1. The implication and what changes from PAF

Assume exactly the uniform perpendicular-acceleration estimate in PAF1,
phase_perpendicular_acceleration_full_target_reduction.md. The same
complete unrestricted one-dimensional target follows. The original
PAF proof first selects a base-Lipschitz amplitude and leaves the
profile unchanged. This proof instead shifts the PROFILE's time and
evaluates the arbitrary Borel amplitude at that same shifted time.
Consequently no time regularity of the encoded amplitude is needed.

Write sigma=2s and

    c_sigma=integral_R(1+z^2)^(-(2+sigma)/2) dz.

The hypothetical two-dimensional stable constants are
lambda/c_sigma,Lambda/c_sigma, just as in PAF1.

## PST2. An exact radial lift with an explicitly small source error

First let g(t,x,v) be a bounded jointly smooth one-dimensional profile
with a bounded second time derivative on the whole time range used below.
It may be extended smoothly in time outside its equation strip. Suppose
on a buffered unit equation cylinder it solves

    T_1 g-I_k g=h,
    k(t,x,v,u)=a(t,x,v,u)|u|^(-1-sigma),

where a is arbitrary Borel, even in u, and lies in [lambda,Lambda].
Set M_0=||g||_infinity and M_2=||partial_t^2 g||_infinity for the
globally extended profile, uniformly in the phase variables. For N>=1,
define in two dimensions

    tau=t+v_2/N,
    F_N(t,x_1,x_2,v_1,v_2)=g(tau,x_1,v_1),
    kappa_N(Y,U_1,U_2,(w_1,w_2))
       =c_sigma^(-1) a(U_2/N,Y,U_1,w_1)
                               |(w_1,w_2)|^(-2-sigma). (PST2.1)

Thus the physical kernel is
kappa_N(x_1,v_1,v_2+Nt,w). Its amplitude is Borel, increment-even,
and has the same stable constants for every N. It is also separately
even in w_2. Define the amplitude at w_1=0 arbitrarily in the allowed
interval; that null hyperplane does not affect any integral.

The radial identity

    integral_R |(w_1,w_2)|^(-2-sigma) dw_2
                    =c_sigma |w_1|^(-1-sigma)

implies the exact operator decomposition

    I_(kappa_N) F_N(t,x,v)
       =I_k g(tau,x_1,v_1)+R_N(t,x_1,v_1,v_2),          (PST2.2)

where, by the separate w_2 symmetry,

    R_N=(1/2) integral_R2 kappa_N(...,w)
      [g(tau+w_2/N,x_1,v_1+w_1)
       +g(tau-w_2/N,x_1,v_1+w_1)
       -2g(tau,x_1,v_1+w_1)] dw.                        (PST2.3)

Use centered differences throughout to justify the identities; their
near-zero Taylor bounds and the bounded tails give dominated
convergence independently of the particular symmetric cutoff. In
(PST2.3), the bracket is bounded by

    min(M_2 |w_2/N|^2,4M_0).

Integrating the stable upper bound first in w_1 and then in w_2 gives

    ||R_N||_infinity
      <=C_(sigma) Lambda N^(-sigma)
                         M_2^(sigma/2) M_0^(1-sigma/2). (PST2.4)

When M_0 or M_2 vanishes the error is zero by direct inspection.
No derivative or modulus of continuity of a enters this estimate.

Because F_N is independent of x_2 and tau is independent of x,

    T_2 F_N=T_1g(tau,x_1,v_1).

Therefore its source is exactly

    h(tau,x_1,v_1)-R_N.                                (PST2.5)

For sufficiently large N, all equation-base shifts |v_2/N|<=1/N
remain in the chosen time buffer. The whole-velocity supremum is
bounded by M_0 because the time extension is global. At v_2=x_2=0,
F_N equals g on the entire one-dimensional target interior.

Applying the hypothetical uniform two-dimensional estimate and sending
N to infinity proves the one-dimensional structural estimate for this
time-smooth profile. Its individual M_2 disappears from the result.

## PST3. Time-smooth profiles suffice for the COMPLETE classical target

Here is the exact approximation payment, without assuming additional
regularity of the original coefficient. Apply the already audited
localization LAR4 in phase_pencil_lipschitz_amplitude_reduction.md to
an arbitrary original classical solution. On a slightly buffered
compact unit cylinder it gives a bounded globally phase-classical
profile g with compact phase support and the extremal sandwich

    M^- g-H_loc <= Tg <= M^+ g+H_loc,
    H_loc<=r^sigma ||h||_infinity+C||f||_infinity.        (PST3.1)

The scale r and the tail constant are structural. Each individual
patch has an open classical neighborhood, including a positive time
buffer, even when that buffer shrinks along a sequence. The cutoff
changes only receiving velocities at the fixed paid tail distance;
no uncontrolled cutoff derivative is evaluated at equation bases.

Extend the profile in time with a smooth cutoff equal to one near
this buffered cylinder, and mollify in the base variables on a scale
epsilon smaller than the buffer. Denote the smooth profiles by
g_epsilon. Their classical jets converge uniformly on every required
compact receiving set:

    g_epsilon ->g,
    (partial_t,grad_x)g_epsilon ->(partial_t,grad_x)g,
    D_v^2 g_epsilon ->D_v^2g.

The compact velocity support permits one common integrable bound by
C min(|w|^2,1) for the centered receiving differences. The same weighted
Taylor argument as LAR2 gives

    ||M^+g_epsilon-M^+g||_infinity
      +||M^-g_epsilon-M^-g||_infinity ->0.              (PST3.2)

The transport converges uniformly too; its bounded velocity factor
causes no loss. Hence g_epsilon satisfies the extremal sandwich with
H_loc+o(1), on a slightly smaller fixed buffered equation cylinder.

Select a Borel even amplitude for THIS smooth profile as follows.
For its centered difference q_epsilon(b,w), the pointwise minimizing
and maximizing stable amplitudes are the usual lambda/Lambda choices
according to the sign of q_epsilon. Their operators are M^- and M^+.
Project Tg_epsilon onto the interval
[M^-g_epsilon,M^+g_epsilon], and interpolate the two amplitudes by the
corresponding scalar mixing parameter. If the interval collapses,
choose either endpoint. This is a measurable even amplitude in the
same stable interval, and its equation source has norm at most
H_loc+o(1). The original rough coefficient is not approximated.

For every fixed epsilon, g_epsilon has a finite global second time
derivative after the compact extension. PST2 applies to its selected
Borel amplitude. First send N to infinity, obtaining a structural
Holder bound independent of this second derivative; then send epsilon
to zero. Uniform convergence of the profiles passes the estimate to g.

Finally use the fixed-patch covering and separated-pair argument of
LAR5. This yields the COMPLETE unrestricted one-dimensional target,
with only structural constants. Thus the original classical C1 time
scope is fully retained; C2 time was only a paid intermediate
approximation, not an added hypothesis of the implication.

## PST4. Exact boundary identified

The kernels (PST2.1) have phase x_1, longitudinal acceleration zero,
and transverse acceleration N. They lie in the transverse-dominant
sector excluded by VAP and VAC. Their time encoding is exact in the
coefficient argument; the only approximation is the explicit collision
source error (PST2.4), which vanishes for each fixed smooth profile.

This is an alternative proof of the already established PAF implication,
not an additional unrestricted regularity theorem. It supplies no
counterexample. It shows precisely why a uniform theorem covering that
remaining vector sector would need an argument capable of resolving
the unrestricted lower-dimensional kinetic problem.

