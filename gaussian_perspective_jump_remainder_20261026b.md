# A full-clock Gaussian posterior jump remainder bound

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: complete auxiliary proof, author checked; independent audit needed.
This supplies a moment-free Gaussian entropy chain-rule integrability
input. It does not itself construct the conditional-prior semimartingale
or prove a full-clock entropy balance or the target estimate.

## GPJ1. Arbitrary coupled states and bounded labels

Let Z be any random vector in R^n, with no moment assumption, and let
F,F' be real hidden labels with |F|,|F'|<=1. Let e be a fixed vector,
Sigma a positive definite covariance matrix, and

    Z'=Z+e W,   W=T(sqrt(q)G),   q>0,

where G is standard Gaussian independent of the prestate data, and the
possibly prestate-dependent map satisfies |T(z)|<=L|z|. No derivative,
oddness, or lower bound on T is needed for this lemma. F' may depend on
the current Gaussian mark. Write phi for the Gaussian density of
covariance Sigma and define

    p(o)=E phi(o-Z),       u(o)=E[F phi(o-Z)],
    p'(o)=E phi(o-Z'),     u'(o)=E[F' phi(o-Z')],
    m=u/p,   delta p=p'-p,   delta u=u'-u,
    R=int u^2/p,          R'=int (u')^2/p',
    ell=e^T Sigma^(-1)e,   e_q=E|F'-F|^2.

The primes on p',u',R' indicate post-jump quantities, not derivatives.
Both densities are strictly positive and |m|<=1. All terms in the
following expression are integrable because 0<=R,R'<=1 and the density
differences have L1 norms at most 2:

    J_q=R'-R-int [2m delta u-m^2 delta p].

The exact quadratic-perspective identity gives

    J_q=int (delta u-m delta p)^2/p' >=0.          (GPJ1.1)

This identity follows by expanding u'=u+delta u and p'=p+delta p
pointwise and using u=mp. In particular, the displayed integral is
automatically finite, even before the quantitative estimate below.

There is a constant C_L such that

    0<=J_q<=C_L[e_q+min(q ell,1)].                (GPJ1.2)

If e=0, the second term is zero and the same argument gives J_q<=e_q.

## GPJ2. Proof of the small-jump estimate without prior moments

For each output o put phi_0=phi(o-Z), phi_1=phi(o-Z'). The numerator in
GPJ1.1 decomposes EXACTLY as

    delta u-m delta p
      = E[(F'-F)phi_1] + E[(F-m)(phi_1-phi_0)]
      = A(o)+B(o).

Weighted Cauchy--Schwarz with weight phi_1 gives

    A(o)^2/p'(o) <= E[(F'-F)^2 phi_1],
    B(o)^2/p'(o) <= E[(F-m)^2 (phi_1-phi_0)^2/phi_1].

Since |F-m|<=2 and (A+B)^2<=2A^2+2B^2,

    J_q <= 2e_q
            +8 E int (phi(o-Z')-phi(o-Z))^2/phi(o-Z') do.

The Gaussian likelihood-ratio integral is exactly

    int (phi(o-z-w)-phi(o-z))^2/phi(o-z-w) do
                                     =exp(w^T Sigma^(-1)w)-1.

Indeed expand the square; the two linear density integrals are one,
and int phi(o-z)^2/phi(o-z-w) do is exp(w^T Sigma^(-1)w) by completing
the Gaussian square. This calculation is translation invariant, so no
moment of z enters. Hence

    J_q<=2e_q+8 E[exp(ell W^2)-1].                 (GPJ2.1)

For q ell<=c_L:=min(1,1/(4L^2)), the pointwise bound on T gives

    E[exp(ell W^2)-1]
      <=(1-2L^2 q ell)^(-1/2)-1 <=C L^2 q ell.

This is valid even when T depends measurably on the prestate, because
the comparison is pointwise in G and uniform over that prestate.

For q ell>c_L use the uniform elementary bound

    J_q <= |R'-R|+2||delta u||_1+||delta p||_1 <=7.

Here min(q ell,1)>=c_L. Combining the two regimes proves GPJ1.2.
The bound does not compare two different Gaussian covariances or two
unrelated priors; it uses the actual coupled pre/post state and label.

## GPJ3. Integrability over the full current clock

Let alpha in (0,1), nu(dq)=c_sigma q^(-1-alpha)dq. For fixed ell>0,

    int_0^infinity min(q ell,1)nu(dq)
       =c_sigma ell^alpha[1/(1-alpha)+1/alpha].     (GPJ3.1)

Thus for a family of coupled updates at each q,

    int J_q nu(dq) <= C[int e_q nu(dq)+ell^alpha]. (GPJ3.2)

If directions theta range over the finite half-surface measure
m(dtheta)=dtheta/2, apply the bound to e_theta=(0,theta) and its actual
directional tail map. Exact DAC disintegration then gives

    int_S int e_(theta,q) nu(dq)m(dtheta)=Gamma_P

when F=f at the original prestate and F'=f at its actual post-jump
state. The same identity applies to any original color jump energy.
This is the SAME pre-prior and original state-dependent kernel at each
event, not a replacement of the dynamics by a reference stable law.

Now independently condition on the full copied covariance C_h of SCM/
DCF and take observation covariance Sigma=2aC_h, where a is bounded
above and away from zero. The directional precision obeys

    ell_(h,theta)=(2a)^(-1)e_theta^T C_h^(-1)e_theta,
    sup_theta E_copy ell_(h,theta)^alpha <= C/h.

Single-h covariance scaling and the alpha-th inverse moment prove the
second statement. Averaging GPJ3.2 over the independent copy gives

    E_copy int_S int J_(theta,q)nu(dq)m(dtheta)
                                          <=C Gamma_P+C/h. (GPJ3.3)

Consequently the jump remainder is absolutely integrable on every
positive-horizon rectangle h_0<=h<=H under the original energy budget,
with bound C(H-h_0)E+C T log(H/h_0) over physical horizon T. Neither
phase moments nor a bound on L_K f is used in this static estimate.

The large-current tail has the stronger uniform bound

    int_(q>Q) J_q nu(dq) <= C Q^(-alpha),           (GPJ3.4)

directly from J_q<=7. The small-current tail satisfies

    E_copy int_(q<=epsilon) J_q nu(dq)
       <= C int_(q<=epsilon) e_q nu(dq)
                    +C epsilon^(1-alpha)h^(-1/alpha),   (GPJ3.5)

using min(q ell,1)<=q ell and the copied first inverse moment.
For a fixed finite original energy measure the first term tends to zero
by monotone convergence; no uniform small-energy tail across unrelated
priors is asserted. Joint theta integration only changes constants.

## GPJ4. Exact intended use and limitations

For p_r and u_r given by Gaussian smoothing of an actual clock-conditioned
state/color law, GPJ1.1 is the nonnegative jump remainder in Ito's formula
for the quadratic perspective u^2/p. GPJ3 supplies the corresponding
compensator integrability on positive-horizon rectangles once the stated
conditional semimartingale has been justified.

One way to derive its weak color drift uses the ORIGINAL product F phi
before conditional projection. In comoving coordinates its drift is
-h_source phi+F L phi+Gamma(F,phi), with no separate L F. Gaussian test
energies and original color energy control the cross term. Establishing
the projected semimartingale and its entropy chain rule remains an
additional analytic step; it is not inferred merely from GPJ3.

The result does not pay the retained attached-color Hessian current down
to h=0, compare different evolving priors, remove an actual exit record,
or prove spatial occupation overlap. The full mathematical target remains
unresolved. The gain is a concrete full-clock posterior jump-remainder
bound with original color energy and no hidden prior phase moments.
