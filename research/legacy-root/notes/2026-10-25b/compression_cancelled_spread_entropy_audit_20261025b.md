# Whole-note audit of compression-cancelled spread entropy

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for CSE1--5 in their auxiliary/conditional scope.
The general centered-posterior circulation remains unpaid. This is an
independent LLM mathematical audit, not formal verification or external
expert certification.

## CSA1. Frozen source and provenance

I read all of `compression_cancelled_spread_entropy_20261025b.md`, frozen
Git blob `27e85517ab3639f527aae58a78bfad4469d46634`. I previously read and
audited the full TTC, CTT, LTB, BCK, and CCS sources and the original target.
The present review independently reconstructs the positive-power drift,
concave tangent, endpoint interpolation, density coercivity, and exact
homogeneous transport identity.

During review I identified an ambiguity between conditional and
unconditional pressure. The author added the explicit independent-BCK-
marginal pressure proof in CSE3 before this final hash was recorded.
The pressure used here has pair killing rate 2Q_*, not the common-clock
conditional pair's rate Q_*. I did not modify the candidate. The review
is not blind; its proposed mechanism and surrounding research context
were available.

## CSA2. CSE1: moment-paid endpoints

Subadditivity of the power kappa/2 gives
`0<=P_epsilon<=R^kappa`. Jensen for the concave power kappa/2 and
`E R^2=(N-1)S` then give

    Psi_0<=C_N m^(1-kappa)S^(kappa/2)
          <=C_N m^(1-3kappa/2)e_2^(kappa/2).

The powers in CSE1.1 are correct. For the unconditional BCK marginal,
the retained q<=1 maps are odd and satisfy `|T^(a,q)(z)|<=L|z|`.
Their second and fourth jump moments have rates bounded respectively by

    c_sigma L^2 integral_0^1 q^(-sigma/2)dq,
    3c_sigma L^4 integral_0^1 q^(1-sigma/2)dq.

The odd expansion terms vanish. Hence the retained generator of v^2 is
bounded and that of v^4 is bounded by C(1+v^2); constant killing only
subtracts Q_* times each nonnegative moment. Bounded initial velocities
therefore give the uniform second and fourth killed moments asserted.

On survival to t, `X_t=X_0+integral_0^t V_r dr`. Jensen in time bounds
its fourth moment using the fourth velocity moments and bounded initial
positions. In this estimate survival at t implies survival at every
earlier r. Cauchy--Schwarz then bounds `E[X_t^2V_t^2; alive]`. Gaussian
spatial convolution of variance at most one preserves these bounds up
to fixed constants.

For p=1-3kappa/2 and r=kappa/2, one has p,r>0 and p+r=1-kappa=a_0<1.
The factorization

    m^p e_2^r=(wm)^p(we_2)^r w^(-a_0)

and Holder exponents 1/p,1/r,1/(1-a_0) prove CSE1.2 exactly. For
`w=1+x^2`, the final integral is finite precisely when
`a_0/(1-a_0)>1/2`, or kappa<2/3. The stated kappa<1/2 is safely within
this range. The same argument with only the mass factor bounds
`integral m^a_0`. Thus the endpoints and the time-integrated error terms
are genuinely paid by the stated moments; no pointwise bound by m is
being asserted. A globally deterministic initial velocity gives zero
spread and zero initial Psi_epsilon.

## CSA3. CSE2: positive drift and the fixed-mass concave tangent

For R_epsilon^kappa the Hessian is

    kappa R_epsilon^(kappa-2)I
      +kappa(kappa-2)R_epsilon^(kappa-4)UU^T.

In the TTC interpolation, the trace term is at least
`l^2q(N-1)`, while the radial quadratic form is at most
`L^2q R_epsilon^2`. Since kappa-2<0, this gives exactly the lower drift
bound in CSE2. The stated N choice supplies a positive structural margin.
Jensen for the negative power kappa-2, together with
`E R_s^2<=R_0^2+NL^2qs`, gives a positive averaged increment bounded
below by a constant times

    Nq(R_0^2+NL^2q)^((kappa-2)/2).

Integrating over `[R_0^2/N,2R_0^2/N]` proves CSE2.1. Other q scales are
nonnegative and can be discarded. At infinity,

    |R_epsilon(V+J)^kappa-R_epsilon(V)^kappa|<=|PJ|^kappa

gives an O(q^(kappa/2)) averaged increment. Its stable-clock integral
is finite because kappa<sigma. The fixed-epsilon Hessian gives O(q)
at zero. The subtraction epsilon^kappa has zero generator.

The Bernstein representation in CSE2 is valid for 0<kappa<2. On a FIXED
mass hyperplane, the Gaussian product average is convex by its positive
Gaussian-center representation. Its negative, and hence the integrated
deficit, is concave. The tangent inequality consequently has the favorable
direction

    D Psi(f)[P_q f-f]>=Psi(P_q f)-Psi(f).

Full joint concavity in the variable mass is unnecessary and is not
claimed. Integration identifies the left side with the original
independent-coordinate collision derivative, just as in CTT with the
inequality reversed. At a spatially convolved point, one may average over
independent latent original positions; all frozen maps satisfy the same
heat bounds, so the argument survives this source mixture.

These derivatives are used in the finite-moment regime supplied by the
actual reference law. The first-variation test has sublinear growth
O(1+|v|^kappa), bounded first and second derivatives at fixed epsilon,
and a uniform kappa-Hölder increment bound at large jumps. Thus the
q interchanges and original-generator pairing are integrable; a bounded-
test assertion is not incorrectly applied to an unbounded positive power.

For BCK, the full represented generator in this calculation is the full
LTB marginal, including its linear small-q baseline. Deleting q>1 from
the ORIGINAL coordinate derivative costs at most

    C_N m^a_0 integral_1^infinity q^((kappa-sigma)/2-1)dq,

by the same increment bound applied one coordinate at a time. This is
finite and uniform in epsilon. The unconditional death direction is
`-Q_*f`; homogeneity of degree a_0 makes its derivative exactly
`-a_0 Q_*Psi_epsilon`. This verifies CSE2.3 and its distinction from a
conditional-law jump sending the whole measure to zero.

## CSA4. CSE3: pressure, exponent, and transport orientation

For the UNCONDITIONAL BCK marginal, take two independent copies using
independent clocks. Their retained scalar increments have zero symmetric
mean and uniformly bounded second-moment rate. The bounded spatial-
primitive pair test therefore has zero retained linear collision drift
and pair killing rate 2Q_*. Endpoint and killing terms are controlled by
the second moments, giving `integral m^2S<=C` exactly as in the ordinary
independent-pair pressure argument. This is not an identification with
BCK's separately averaged conditional pressure.

Put p_0=(sigma-kappa)/2. Jensen for the convex negative power of R^2
gives the stated lower bound by `C_N m^a_0 S^(-p_0)`. The substitution
`S=m^((a_0-2)/(p_0+1))y` makes both source and pressure terms have mass
power

    q_0=(a_0+2p_0)/(1+p_0)
        =(1+sigma-2kappa)/(1+sigma/2-kappa/2).

The positive function y^(-p_0)+y has a positive minimum. The condition
q_0>1 is exactly sigma>3kappa. Zero variance is interpreted with an
infinite source when m>0; zero mass is defined separately. For m<1 the
mass term suffices. This proves CSE3.2 with the claimed exponent.

The positive collision source has the orientation

    Psi(T)-Psi(0)>=integral Transport
                       +c integral Source-integral PaidErrors.

Thus an upper bound for the source needs a LOWER bound for the signed
transport integral, exactly as stated. Endpoints and error integrals are
paid by CSE1. The negative-power source increases monotonically as
epsilon decreases, so its limit is justified once that uniform lower
transport bound is supplied. It has not been supplied here.

For completeness, regularized balances at positive Gaussian spatial
smoothing can be justified by localization without extra moment
assumptions. The retained BCK generator propagates every even velocity
moment by the same polynomial expansion as the fourth moment, since
`integral_0^1 E|J|^(2j)nu(dq)<infinity` for j>=1. The position moments
follow as above. The spatial Gaussian score is bounded by a fixed-
smoothing constant times |x|+|y|. First-variation transport terms have
at most polynomial degree kappa+2 in source position/velocity and x.
Taking a sufficiently high available moment makes their posterior
moment exponent smaller than a_0; the weighted Holder argument from
CSE1 then proves spatial integrability. This establishes the ordinary
fixed-positive-smoothing calculus, not uniformity as smoothing vanishes.

## CSA5. CSE4: exact homogeneous cancellation reconstructed

Work only in the smooth, decaying, finite-moment scope stated in CSE4.
Under free transport,

    Dm=-mb_x,
    Dpi=b_x pi-z(m_x/m)pi-z partial_x pi,
    D=partial_t+b partial_x, z=v-b.

These formulas follow directly by differentiating f=m pi and integrating
the free transport equation in velocity. The centered spatial derivative
is `eta_x=partial_x pi+b_x partial_v pi`, so
`partial_x pi=eta_x-b_x partial_v pi`.

Differentiating J in its N slots first gives the terms
`N b_xJ-N(m_x/m)E[z_1P]-N E integral zP partial_x pi`.
Integration by parts in the last term after the substitution produces
`-N b_xJ-N b_x E[z_1 partial_1P]`; the first two mass terms cancel.
By symmetry of the product and Galilean invariance,

    N E[z_1 partial_1P]
      =E sum_i(V_i-b)partial_iP=kappa J.

This proves CSE4.1. For mass degree a, the material derivative of m^a
adds `-a b_xm^aJ`, while converting the integrated material derivative
to physical time adds `+b_xm^aJ`. The remaining mean-compression
coefficient is therefore exactly 1-a-kappa. Setting a=1-kappa proves
CSE4.2, with the displayed signs and no missing derivative of b.

The homogeneous kernel R^kappa is locally weakly differentiable at the
diagonal for kappa>0; smooth posterior densities and the stated decay
justify the velocity integrations by parts. The candidate does not apply
this unregularized identity to a rough actual posterior.

If the centered density rho(x,z)=pi(x,z+b(x)) is even in z, its derivative
at fixed z is also even. Thus both pi and eta_x are even in centered
coordinates. Simultaneous reflection of all centered sample velocities
leaves P invariant and reverses the factor z in each residual term.
Both terms therefore vanish. This is an instantaneous transport identity
for such smooth posterior families, not a claim that free transport or
increment-even collisions preserve posterior symmetry.

## CSA6. The regularized Euler defect and final scope

For reference, the exact regularized defect is

    E_epsilon(V)=sum_i(V_i-b)partial_iP_epsilon-kappa P_epsilon
      =kappa[epsilon^kappa
               -epsilon^2(epsilon^2+R^2)^((kappa-2)/2)].

It lies between zero and kappa epsilon^kappa. At a=1-kappa it leaves
the additional transport term

    -integral m^a b_x E_(pi^N)E_epsilon dx.

The sign of b_x is unrestricted, and no uniform zero-smoothing bound
for this term follows just from the pointwise epsilon^kappa factor.
The candidate explicitly retains this defect and restricts the exact
cancellation identity to the smooth unregularized scope. This separation
is mathematically sound.

The new functional has a valid positive collision source, moment-paid
endpoints, a density exponent greater than one, and exact removal of
mean compression at the chosen homogeneity. Its centered-posterior
skewness/shape circulation remains uncontrolled. No symmetric-posterior
hypothesis is supplied by increment evenness, and no general lower
transport bound or original target conclusion is proved.
