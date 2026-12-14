# A flat-curvature power perturbation retains a fractional dilation gap

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **FPG37**.
Status: exact second variation in a realizable Gaussian-prior limit,
with the full stable marks and literal capped copy. This is a diagnostic
positive mechanism, not a prior-uniform or native-history theorem.

## 1. The question and the actual scalar source

Use the complete IPF35 receiving identity, exact
`70e26e371c0f9e102cdb6995ff78046a0bc8a26f`, and its matching audit
`e6c6f608ad3b0cdbf485434f654274cbfa738f37`. PCD37 gives its exact
paired scalar dual. The formal local Schur reserve in IPF tends to
zero with p. A proposed small-amplitude countertest of a stronger
FULL stable reserve must also retain the positive paired-curvature
term in I8. For a generic field sinusoid that term is first order
in amplitude, while the Schur calculation is second order.

Here the TRUE receiving fields are odd perturbations about every
occupied sending velocity. Thus their paired second increment is
IDENTICALLY zero for every mark, not merely small on short marks.
The source reserve is exactly retained, with value zero. This is
a stronger test than dropping it from a local Hessian calculation.

Normalize the isotropic stable measure by

    int (1-cos(b w_1))nu(dw)=|b|^sigma, 0<sigma<2,
    beta=sigma/2.

The same measure is the Gaussian variance mixture with
`nu_beta(ds)=beta/Gamma(1-beta) s^(-1-beta)ds` and Gaussian
velocity increment of covariance 2s I. Other consistent stable
normalizations multiply all the displayed currents equally.

## 2. The limiting prior and its genuine Gaussian posterior

The simple calculation is per period in one spatial coordinate x.
The two colors s=+1,-1 have sending velocity zero, equal mass,
and spatial densities proportional to

    1+s epsilon cos(omega x),  |epsilon|<1/2.

They occupy disjoint parallel spatial sheets in a second spatial
coordinate; section 6 realizes the period calculation as a limit
of finite ordinary priors and full positive Gaussian covariances.
At every occupied sender the active u_s equals a fixed u_* in
(0,1/2), and the other u is zero. Put

    c=r(1-p)+kp, r,k>1, 0<p<1/2, kp>=1,
    n_*=u_*^c 2^(1-p),
    D_p=r(r-1)(1-p)+k(k-1)p.

In the modulated coordinate the physical Gaussian covariance is

    Gamma=[[A,C],[C,D]], D>0, a=A-C^2/D>0,
    gamma=C/D, b=omega gamma, m=exp(-a omega^2/2).

For the translation-invariant per-period limit, its ACTUAL
conditional color posterior is

    zeta_s(y)=[1+s epsilon m cos(theta_y)]/2,
    theta_y=omega(y_x-gamma y_v).                    (F1)

The true IPF slots are P_r=u_*^r P and a_s=u_*^k P zeta_s.
There is no replacement by an independently chosen posterior.

## 3. Full odd receivers and the complete second variation

For the displayed limit use the actual receivers

    u_s(x,v)=u_*[1+s eta sin(omega x) sin(b v_1)],
    eta=O(epsilon).                                  (F2)

They obey 0<u_s<1 for sufficiently small eta and
`u_s(x,w)+u_s(x,-w)=2u_*` at every occupied v=0.
Thus J_(f_s)=0 there for f_s=H(1-u_s); the wrong cap is H on
the same sheet and also has J=0. Static fields have material
derivative zero at these v=0 senders. This verifies the complete
instantaneous source calculation at the occupied sources.

Let theta=omega x and alpha=b w_1. The first-order colored
backprojection, computed from F1, is

    phi_s(x,v)=p u_*^(c-k)2^(1-p)
       [1+(p-1)s epsilon m^2 cos(theta-bv_1)+O(epsilon^2)].

The base backprojection has no first-order term. Insert these
ACTUAL backprojections and F2 into I8. After averaging theta
and the two source densities, the complete physical N integrand,
through quadratic order and before stable integration, is

    q n_* { [p(1-p)epsilon^2 m^2/2](1-cos alpha)
          -[kp(1-p)epsilon eta m^2/2]sin^2 alpha
          +[D_p eta^2/4]sin^2 alpha }.                (F3)

Here q>0 is a constant full even row. The subtraction of the
actual linear field source in I8 is included. All other-color
receivers vanish on these sheets. The paired-curvature reserve
is exactly zero, so no favorable term was omitted.

One way to check F3 is to write s_receiver=1+x, with
`x=s eta sin theta sin alpha`. The completed receiver is

    (phi_*'-phi_*)+u_*^(k-r)(phi_s'-phi_s)
      +x[r(phi_*'-phi_*)+k u_*^(k-r)(phi_s'-phi_s)]
      +(x^2/2)[r(r-1)phi_*+k(k-1)u_*^(k-r)phi_s]

through second order, multiplied by u_*^r. The source-density
modulation produces the first term of F3. The odd cross term
uses the literal integral of sin^2 theta, equal to one half.

Every mark is present. The exact stable identities are

    int sin^2(bw_1)nu(dw)=2^(sigma-1)|b|^sigma,
    int (1-cos(bw_1))nu(dw)=|b|^sigma.               (F4)

Minimizing the quadratic in eta gives
`eta_*=kp(1-p)epsilon m^2/D_p`. The complete physical current is
therefore at least, to second order,

    q n_* [p(1-p)epsilon^2 m^2/2]|b|^sigma
       [1-alpha_p m^2 2^(sigma-2)],
    alpha_p=k^2 p(1-p)/D_p.                          (F5)

The coefficient satisfies alpha_p<=1, since

    D_p-k^2p(1-p)
      =r(r-1)(1-p)+pk(kp-1)>=0.                     (F6)

Consequently the remaining fraction in this diagnostic is at
least `1-2^(sigma-2)>0`, uniformly in p and k in the declared
range. When k=r+(c-r)/p, this survives p tending to zero at
every fixed sigma<2. It degenerates as sigma tends to two.

The same lower bound holds if the receiver sinusoid has a fixed
frequency b_0 different from b. Its cross integral is
`int sin(b_0w_1)sin(bw_1)nu`; Cauchy--Schwarz and F4 bound its
squared contribution by the same right side of F5. Thus the
field need not be chosen separately at each covariance within
a fixed compact family in order for this quadratic lower bound
to hold. This is still a second-variation assertion.

## 4. The literal capped copy, including its changed decision

At the same frozen prior, the optimized IPF value is

    N(Gamma)=n_*[1-p(1-p)epsilon^2 m^2/4]+O(epsilon^3).

The ACTUAL variance copy replaces Gamma by
`Gamma+2s e_v e_v^T`; it changes the optimum posterior. Its
conditional spatial variance becomes

    a_s=A-C^2/(D+2s),
    a_s-a=2 gamma^2 s/(1+2s/D).

For a cap B>0 the literal whole-copy generator at intensity c_obs
is therefore, through second order,

    c_obs n_* [p(1-p)epsilon^2 m^2/4]
       int [1-exp(-2b^2(s wedge B)/(1+2(s wedge B)/D))]
                                                   nu_beta(ds). (F7)

This is the optimized new value minus the old value, not an
old-decision linearization. In particular its adaptation term
must not be added once more. All small variance marks and the
atom induced at the literal cap are included.

The integral in F7 is at most

    int [1-exp(-2b^2s)]nu_beta(ds)=2^beta |b|^sigma.   (F8)

Combining F5--F8 shows that, on this diagnostic, any fixed

    c_obs/q < 2^(1-beta)[1-2^(sigma-2)]              (F9)

leaves a strictly positive complete quadratic current after the
whole capped copy. There is no p-dependent loss in F9. A strict
margin permits the higher-order remainder to be made smaller
by choosing epsilon afterward, at fixed p,k and covariance.
The statement is NOT uniform in a simultaneous epsilon,k limit.

For the exact Jensen gap Z=N-U_c, the observer-independent baseline
has its own physical quadratic current

    q u_*^c [c(c-1)eta^2/4]2^(sigma-1)|b|^sigma.     (F10)

It must be subtracted. Equivalently replace D_p in F3--F5 by
`D_p-2^(p-1)c(c-1)`. With r,c fixed and
`k=r+(c-r)/p`, this denominator is positive for sufficiently
small p, and its resulting alpha coefficient is `1+O_(r,c)(p)`.
The retained fraction therefore tends to the SAME positive
`1-m^2 2^(sigma-2)`. A strict version of F9 still gives a
positive complete Z second variation for sufficiently small p.
This includes the actual baseline current, not a presumption
that it vanishes. On a native history its total variation has
a separate paid ledger; that history is not asserted here.

## 5. What the small-amplitude calculation actually establishes

The local Schur cancellation uses both the odd and even parts
of the optimal field increment. Its even part would make the
retained delta J source first order in epsilon. Enforcing the
exact paired-mean constraint removes that part. Stable integration
then changes the relevant quadratic ratio by 2^(sigma-2).

Thus the formal O(p) local reserve does not itself refute a
stronger full stable reserve. The proposed all-mark small-amplitude
test actually exhibits a strict fractional gap. It does not prove
such a reserve for large posterior changes, the mean-changing
branches of PCD, rare source weights, or arbitrary actual priors.

## 6. Realization by finite Gaussian priors, with true caps

Here is a precise ordinary-space realization of the period
calculation. Work in physical dimension two. For R an integer
number of periods, let mu_s have density
`(1+s epsilon cos(omega x_1))/(4R)` on |x_1|<=R,
and be concentrated on x_2=s h and v=0. Each has mass one half.
Use the full covariance Gamma tensor I_2 and disjoint smooth
spatial tubes around x_2=+h and x_2=-h for the two u fields.
At their occupied sheets use

    u_s(x,v)=2u_*/[1+exp(s lambda h v_2
                -2 atanh(s eta sin(omega x_1)sin(bv_1)))]. (F11)

Choose lambda with the sign of C and
`k|lambda|>2(1-p)|C|/(AD-C^2)`; take lambda=0 if C=0.
The exponent is odd under v->-v. Thus F11 has value u_* at
v=0, satisfies the exact paired-mean condition for every full
velocity mark, and stays in [0,2u_*] within its own tube.
Smoothly multiply by a spatial tube function equal to one at
the occupied sheet. The two supports are disjoint, so the global
caps f_i=H(1-u_i) satisfy max(f_0,f_1)=H everywhere. The static
source and J statements above hold at every occupied sender.

The only exponential growth of the colored backprojection along
v_2 comes from the two Gaussian sheet likelihoods; its rate is
at most `2(1-p)h|C|/(AD-C^2)`. F11's k-th power suppresses that
growth on the adverse half-line. On the other half-line the
colored first variation is bounded. Hence the complete receiving
products are bounded uniformly for h in (0,1], at fixed p,k,
epsilon,eta,Gamma; their paired small-mark remainders have the
corresponding uniform quadratic bound. This justifies stable
dominated convergence as h tends to zero. The limit of F11 is
exactly F2, not a substituted posterior field.

Next send R to infinity through periods. At h=0 the two source
densities have ratios bounded above and below, independently of
R. Their posterior color probabilities and first variations are
therefore bounded at fixed p. Gaussian localization on a fixed
interior strip gives F1 and its backprojections; the relative
mass of the boundary strip tends to zero. Uniform paired kernel
bounds justify the full stable integral. The same argument for
the optimized values and their small-s derivatives justifies
the capped-copy integral, dominated by C min(s,1).

Finally send epsilon to zero with eta proportional to epsilon.
All limits are in this stated order at fixed p,k. The receiving
fields, ordinary Gaussian priors, and literal copy agree before
taking these limits. Their own heights are H(1-u_*), not native
own-zero heights, and no global source-feasible future law is
asserted. Nor is one field constructed for the entire unbounded
RTO covariance distribution. The result is a realizable static
test of the finite-current mechanism, with these limitations kept.
