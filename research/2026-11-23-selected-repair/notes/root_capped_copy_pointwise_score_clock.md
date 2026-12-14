# A sufficiently small capped observer has a pointwise score-clock comparison

Date: 23 November 2026. Author: `/root`.
Identifier: **CPC37**.
Status: **proved auxiliary kernel comparison; independent audit requested**.
This pays the negative part of the literal unweighted Gaussian floor/copy
operator by the actual fixed-output score clock. It does not pay the product
cross term of a corrected kernel and does not resolve the target.

## 1. Purpose and exact conventions

RTO35 (`b892602da21bb595d11a16dc13a3cc885e57455c`) uses a capped future
Gaussian-variance observer. Its cap improves the native fine face, but Gaussian
density is not pointwise monotone in covariance. Therefore one cannot cancel
its copy pointwise by merely citing covariance monotonicity of entropy.

GSC37, `potential_gaussian_negative_kernel_score_clock.md`, exact blob
`ce1767a307c609feac6bdcec4697eb7304b337fa`, proves a full-mark negative
Gaussian-curvature estimate and a bounded actual fixed-output clock. Its
independent audit is `d8ad894ad275ba2a946f26cacf4f71138077be3b`.
The proof below shows that the literal capped copy can enter that same clock,
provided its positive intensity is chosen sufficiently small in terms of the
structural parameters. It is fixed before constructing the actual law.

Let `sigma in (0,2)`, `beta=sigma/2`, and let K be a centered phase Gaussian
with covariance Gamma. Suppose the physical jump map L satisfies

    L^T Gamma^(-1)L = kappa^2 I_d.

This is exactly RTO's scalar-block covariance geometry, not a restriction on
the original physical coefficient row. For a displacement e from source to
output set

    xi=kappa^(-1)L^T Gamma^(-1)e, rho=|xi|.

Use the same positive Gaussian-variance representation of the constant stable
row in NFR/RTO. Thus, for a structural normalization `c_(d,sigma)>0`,

    L_1 K = c_(d,sigma) int_0^infinity
                  [K_(Gamma+s LL^T)-K_Gamma] s^(-1-beta)ds.

For a cap b0>0 and observer intensity c>0 define its literal copy operator

    B_(c,b0) K = c c_(d,sigma) int_0^infinity
            [K_(Gamma+min(s,b0) LL^T)-K_Gamma]s^(-1-beta)ds. (C1)

There is no deletion of physical stable marks in C1. Only the independent
observer variance is capped.

## 2. Scalar ratio and claim

The matrix determinant and inverse identities give the exact ratio

    K_(Gamma+s LL^T)(e)/K_Gamma(e)
       = R_u(rho)
       = (1+u)^(-d/2) exp[rho^2 u/(2(1+u))], u=kappa^2 s. (C2)

Write

    I(rho)=int_0^infinity [R_u(rho)-1]u^(-1-beta)du,

    J_A(rho)=int_0^A[R_u(rho)-1]u^(-1-beta)du
                         +A^(-beta)[R_A(rho)-1]/beta,     (C3)

where `A=kappa^2 b0`. All these integrals converge for fixed rho: at zero
the increment is O(u), and at infinity the integrand is bounded.

For every a0>0, there is a structural `c_*>0` such that, whenever
`0<c<=c_* a0`, there are finite structural constants C,R0 with

    [-(a0 L_1 K-B_(c,b0)K)(e)]_+
             <= C a0 kappa^sigma K(e) 1_(rho<=R0),        (C4)

uniformly in Gamma, kappa and the cap b0. In particular, for every fixed
`0<r<min(1,sigma)`, the indicator in C4 can be replaced by
`C_r <xi>^(-r)`.

The constants in C4 may depend on d,sigma, but not on the normalized cap A.
This uniformity avoids requiring exponential moments of inverse covariance.

## 3. Uniform control of the capped atom at large score

Let `I_+` and `I_-` be the integrals of the positive and negative parts of
`R_u-1`, respectively. Since `R_u(rho)>=(1+u)^(-d/2)`,

    I_-(rho)<=C0:=int_0^infinity
                   [1-(1+u)^(-d/2)]u^(-1-beta)du<infinity. (C5)

Also on u in [1,2], `R_u>=3^(-d/2) exp(rho^2/4)`. Hence
`I_+(rho)` tends to infinity and can be made at least `2C0` by choosing
one structural lower threshold R0 for rho.

Differentiation gives

    partial_u log R_u = [rho^2-d(1+u)]/[2(1+u)^2].        (C6)

For rho large put `u_*=rho^2/d-1>0`. The ratio increases up to u_* and
decreases afterwards. There are three cases for an arbitrary cap A>0.

* If `A<=u_*/2`, then `R_u>=R_A` for every u in [A,2A].
* If `A>=2u_*`, then `R_u>=R_A` for every u in [A/2,A].
* If `u_*/2<A<2u_*`, then

      R_A >= (d/(2rho^2))^(d/2) exp(rho^2/2-d).

  Indeed `1+A<=2rho^2/d` and `rho^2/(1+A)<=2d`. Increase R0 so this
  lower bound is at least `2^(d/2+1)`. For u in [A,2A], the exact ratio
  in C2 gives `R_u/R_A>=2^(-d/2)`, since its exponential factor increases
  with u. Therefore

      R_u-1 >= 2^(-d/2-1)(R_A-1)>0.

In all three cases, if `R_A>1`, one of these two adjacent intervals gives

    A^(-beta)(R_A-1)/beta <= C_atom I_+(rho),
    C_atom=2^(d/2+1)/(1-2^(-beta)).                       (C7)

If `R_A<=1`, its capped-atom contribution is nonpositive and the same
upper bound is immediate. The interval [A/2,A] has no smaller weighted
mass than [A,2A], so the displayed single C_atom covers every case.

Consequently, for every A>0 and rho>=R0,

    J_A(rho)<=(1+C_atom) I_+(rho)
                              <=2(1+C_atom) I(rho),      (C8)

where the last inequality uses `I_+>=2I_-`. In this region I is positive.
Choose, for example,

    c_* = 1/[4(1+C_atom)].                               (C9)

Then `a0 I-c J_A >= (a0/2)I>=0` for all rho>=R0, regardless of A.

## 4. The bounded-score region and the full physical row

For rho<=R0, the elementary C2 bounds are

    |R_u-1|<=C_R0 min(u,1), u>0.

For u<=1 this follows by differentiating C2 on a compact parameter set;
for u>=1 use `R_u<=exp(R0^2/2)`. Thus I is uniformly bounded in absolute
value, and so is J_A: its capped-atom term is bounded by
`C min(A^(1-beta),A^(-beta))<=C`. Equations C2--C3 scale both operators
by `c_(d,sigma)kappa^sigma`. Together with C8--C9 this proves C4.

Now let a source-dependent physical row have the form

    q0(z,w)=a0+r(z,w), 0<=r<=Q, r(z,w)=r(z,-w).

The extra row can be bounded below by its full paired negative Gaussian
curvature. GSC37 gives

    (L_r K)(e)>=-C Q kappa^sigma K(e)<xi>^(-r0)
                 for any fixed 0<r0<min(1,sigma).          (C10)

Combining C4 and C10 yields the complete pointwise kernel inequality

    (L_(q0,z) K-B_(c,b0)K)(e)
       >=-C_(d,sigma,r0,a0,Q) kappa^sigma
                                      K(e)<xi>^(-r0).    (C11)

This retains the positive and negative parts of the actual capped copy;
it is not a comparison of density values by covariance monotonicity.
The physical row may depend arbitrarily on its source and mark, subject
to its evenness and bounds.

## 5. Compatibility with the actual-history clock and decision reserve

For the RTO observer, choose its intensity c once with
`0<c<=c_* (3a/4)`, reducing it further if necessary to keep c<=a/4.
All CFC/RTO moment, continuity and native-face statements remain at a
fixed positive structural intensity; no limit c->0 is taken.

At a source with actual row q in [a,b], hold back the constant row a/4
and apply C11 to `q0=q-a/4`, whose lower bound is `a0=3a/4`. Its right
side is exactly a constant multiple of GSC's score clock. The same TPD
argument, with the appropriate fixed row lower bound, gives a uniform
conditional future clock at every honest physical starting stop, after
the independent covariance is averaged. The cap b0 may equal RTO's
own-time value `A_cap(T-t)^(2/sigma)`; C11 is uniform in that value.

This observer choice leaves room for NFR's finite joint-to-decision
comparison: choose R so its comparison loss `epsilon_R b<=a/8`.
The held-back a/4 frozen decision current can then retain at least a/8
of its same-prior decision reserve in a compatible completed calculation.
This paragraph identifies available constants; it does not claim that
a new weighted kernel already has the original Gaussian copy identity.

## 6. Exact remaining weighted-kernel issue

If a translated universal superpotential P produces `w=exp(-gamma P)`
and a modified observation kernel k=K w, then C11 controls the term

    w(L_(q0,z)K-B_(c,b0)K).

It does not control the other terms in the exact product

    (partial_t+L_(q0,z))(Kw)-w B_(c,b0)K
      = w(L_(q0,z)K-B_(c,b0)K)
          +K(partial_t+L_(q0,z))w+Gamma_(q0,z)(K,w).       (C12)

The time derivative here is the potential part with the realized future
covariance treated through its separate boundary copy. At a finite
observer truncation this convention is literal. Its untruncated use
requires the corresponding full current identity.

The potential may make its own second term favorable, but the mixed
receiving term in C12 is signed. Likewise the correct copy of a weighted
kernel is `w(K*G)`, which need not equal `(wK)*G`. Those terms, the old
decision first variation, and the signed gray baseline must all be kept
in any proposed closing estimate. C11 supplies an honest full-copy clock
resource for that calculation; it is not the completed calculation.
