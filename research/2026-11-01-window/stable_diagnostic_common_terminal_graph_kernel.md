# The terminal graph construction has a common comparable endpoint kernel

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: direct auxiliary consequence of the audited finite-stage and
accumulation construction in `root_common_field_terminal_velocity_graph.md`
(JFG). This is the joint-coordinate analogue of CST. It concerns the
unconditioned endpoint and initial labels inserted before the additive
waiting interval, not retained future clocks or late hidden innovations.

## CTG1. The actual common future kernel

Write `g(t)=T-t`, `Z=(Y,V)`, `Y=X+gV`, and let pi be normalized Haar
measure on the two-dimensional torus. JFG uses coefficient one up to
`t0=tau_1=T-h_1>T/2`. Let `P=P_(0,t0)` be this additive focal transition
and R the actual common transition from t0 through all stages to T.

R is a measurable Markov kernel on the focal torus. Indeed the same
periodic deterministic coefficient has a unique strong solution on
every finite stage; the bounded predictable stable integral converges
at T for each initial point. The limit of the measurable finite-stage
solution maps, with any fixed default where it fails to exist, defines
a jointly measurable map. Each such exceptional section has driving-
noise probability zero. Averaging independent future driving noise
gives R. Periodic translation of the initial focal point commutes with
this construction. No selection assertion about a different arbitrary
rough limiting law is used.

The terminal kernel from initial focal torus point z is

    K(z,dw)=integral P(z,dz') R(z',dw).               (CTG1)

The actual JFG terminal graph measure is `mu=pi R`, since its initial
Haar law is preserved during the additive wait.

## CTG2. Uniform smooth upper bound for the initial wait

For `xi=(k,l)` in Z^2 the Fourier multiplier of P is

    exp[-A(xi)],   A(xi)=integral_0^t0 |(T-t)k+l|^sigma dt.

There is a constant `c_(T,sigma)>0` such that

    A(xi)>=c_(T,sigma)|xi|^sigma.                   (CTG2)

To see this, restrict the integral to `[0,T/2]`. Its value on the unit
circle in R^2 is continuous and never zero: a nonzero affine function
`(T-t)k+l` cannot vanish for almost every t on a nondegenerate interval.
Compactness gives a positive minimum, and homogeneity proves CTG2.

Thus P has a smooth convolution density p relative to pi and, for every
integer m>=0,

    ||D^m p||_infinity
      <=C_m sum_(xi in Z^2) (1+|xi|)^m exp(-c|xi|^sigma)<infinity.

In particular `P(z,.)<=C_(T,sigma) pi` for every z. All these constants
are independent of the Riesz frequencies and subsequent stage fields.

## CTG3. Uniform positive lower bound by two selected Gaussian marks

Let `nu(dw)=c_sigma |w|^(-1-sigma) dw` be the real scalar stable
Lévy measure and gamma the standard Gaussian density. There exists
`kappa>0` such that

    nu(dw)>=kappa gamma(w) dw.                     (CTG3)

Indeed the continuous positive ratio `c_sigma |w|^(-1-sigma)/gamma(w)`
tends to infinity at both zero and infinity. Split off this finite
Gaussian-mark channel as an independent compound Poisson process;
the remaining symmetric Lévy measure is nonnegative. Symmetry gives
zero drift in the common symmetric truncation convention.

Set `I_1=(0,T/8)` and `I_2=(3T/8,T/2)`. Consider the event that the
selected channel has exactly one mark in each interval and no other
mark before t0. Its probability is

    exp(-kappa t0) kappa^2 (T/8)^2
      >=exp(-kappa T) kappa^2 (T/8)^2=:p_*>0.       (CTG4)

Conditionally on its two times r1,r2, its joint focal increment is

    (T-r1,1) W1+(T-r2,1) W2,

where W1,W2 are independent standard Gaussians. Its covariance is
`Sigma=e1 e1^T+e2 e2^T`, with `ej=(T-rj,1)`. Uniformly in these times,

    det Sigma=(r2-r1)^2>=(T/4)^2,
    trace Sigma<=2(1+T^2).

The covariances therefore lie in a compact subset of the positive
definite matrices. Their periodized Gaussian densities have a common
strictly positive lower bound relative to pi: for any torus point
choose its representative in `[-pi,pi]^2` and use just that term in
the Gaussian periodization. The determinant and eigenvalue bounds
give a positive uniform lower bound for that term.

The independent remaining additive stable noise may have any law;
convolution preserves this lower bound. Averaging the selected times
and retaining CTG4 proves

    c_(T,sigma) pi<=P(z,.)<=C_(T,sigma) pi
                      for EVERY initial focal point z.             (CTG5)

No terminal density assertion for the later variable coefficient
stages is involved in this argument.

## CTG4. Singular forward endpoints and smooth backward dependence coexist

Apply the same positive future kernel R to CTG5:

    c mu<=K(z,.)<=C mu for EVERY z.                 (CTG6)

Consequently all initial focal points have endpoint laws on the same
terminal velocity graph, and all their position marginals are singular
with respect to circle Lebesgue measure. These laws are nevertheless
uniformly mutually comparable. The constants c,C depend on T and
sigma, not on the Riesz frequency choices or stage count.

For any bounded measurable periodic terminal test phi, put `h=R phi`.
Then `K phi=P h`, `||h||_infinity<=||phi||_infinity`, and CTG2 gives

    ||D^m K phi||_infinity
       <=C_(m,T,sigma)||phi||_infinity.              (CTG7)

In physical initial coordinates the focal point is `(x+Tv,v)`; the
linear change of variables preserves all orders of smoothness with
the corresponding T-dependent constants. This claim concerns tests
periodic in the joint terminal coordinates `(X_T,V_T)`.

If an arbitrary input label B changes only the initial focal point
(or its distribution), while the future noise is averaged normally,
CTG6 holds for every conditional endpoint law and for their mixture.
Their likelihood ratio is at most C/c, so

    I(B;(X_T,V_T) mod 2pi)<=log(C/c).                (CTG8)

Thus JFG is not by itself a backward Hölder counterexample or an
example of mutually singular initial-label fibers. Its separate
fixed-terminal raw/noisy information diagnostic concerns labels
inserted near T after the additive wait, with selected future marks
retained. CTG8 does not apply to that experiment. None of CTG1--8
provides the unresolved source-time-averaged TGI stability estimate.
