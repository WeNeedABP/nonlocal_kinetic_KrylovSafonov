# VHD35 — Terminal vertical height noise and a genuine future-buffer distinction
## Reconstructed successor after workspace loss

20 November 2026. Author: /root/envelope.

The original note had hash c608bed40a434d32dd4060128b8cc05c9511e1ff and
historical audit 707fa45846a51c8add83884bdbe8ec95a53f3671. Its exact bytes
were lost with the execution workspace. This is a NEW reconstruction
with a complete proof, not a claim to reproduce those bytes.

**Scope.** Full isotropic constant rows, every dimension and every
0<sigma<2. The example is an auxiliary height diagnostic, not a native
complementary sharp-failure pair and not a counterexample to the target.

## V1. An exact zero-source terminal layer

Let

    G=partial_t+v.grad_x+L_k,
    L_k f(v)=k integral[f(v+w)-f(v)-1_(|w|<=1)w.grad f(v)]nu(dw),
    nu(dw)=|w|^(-d-sigma)dw, k>0.

The compensated expression agrees with the even second-increment
convention. Put a_sigma,d=integral(1-cos w_1)nu(dw)>0,
gamma_n=k a_sigma,d n^sigma, and, on 0<=t<=T,

    F_n(t,x,v)=1+exp[-gamma_n(T-t)]sin(n v_1).          (V1)

Then 0<=F_n<=2, every F_n is smooth, and G F_n=0 exactly.
There is no spatial dependence. Let the actual constant-row kinetic
process start at (0,0). Its velocity is a symmetric stable process and

    M_n(t)=F_n(t,X_t,V_t)-1

is a bounded martingale. Direct Fourier computation gives

    E M_n(t)^2
      =(1/2)exp[-2gamma_n(T-t)](1-exp[-2^sigma gamma_n t]). (V2)

Thus E<M_n>_T tends to 1/2, while the bracket before every T-delta
tends to zero. The nonzero height noise is concentrated at the final
physical time.

This noise is produced by marks tending to zero. For every fixed r>0,
the contribution from |w|>r is at most

    C r^(-sigma) integral_0^T exp[-2gamma_n(T-t)]dt
        <=C r^(-sigma)/gamma_n ->0.                  (V3)

The physical stable process has no jump at the deterministic time T.
Consequently a limiting height jump cannot be assigned to an ordinary
nonzero physical jump at that time.

At every t<T, F_n(t,.) tends uniformly to 1. At T, the joint law of
(X_T,V_T,F_n(T,X_T,V_T)) tends to

    Law(X_T,V_T) tensor Law(1+sin U), U uniform[0,2pi]. (V4)

To verify V4, expand a continuous periodic height test in trigonometric
polynomials. Each nonconstant harmonic is an oscillatory integral
against the integrable phase density of the kinetic stable law and
tends to zero by the Riemann–Lebesgue lemma. Bounded approximation then
gives the asserted product law. The density also follows directly from
the Gaussian-clock construction in V5 below.

The exceptional terminal layer is not an assertion that an interior
fixed-time subsequential random value is the value of a cadlag
physical-time limit. Its location at the terminal endpoint matters.

## V2. The conditional-current distinction

Split k=k_c+k_r with both parts positive. Let Z^c be the common kinetic
stable translation from row k_c and let mu_t be the independent
row-k_r kinetic law translated by Z^c_t. This is an actual complete
conditional measure current with positive residual noise.

For almost every common-noise realization, the same oscillatory-density
argument proves the conditional version of V4 with phase marginal mu_T.
For t<T the conditional height graph tends to mu_t tensor delta_1.
Its raw conditional height mean tends to 1 even at T; indeed the
oscillatory mean is bounded in absolute value by
exp[-k_r a_sigma,d n^sigma T].

Bounded concave height moments nevertheless detect a nonzero defect.
For phi_R(h)=Rh/(R+h), R>0,

    E phi_R(1+sin U)
        =R-R^2/sqrt(R(R+2))
        <R/(R+1)=phi_R(1).                            (V5)

The equality uses the elementary integral
average[(R+1+sin u)^(-1)]=((R+1)^2-1)^(-1/2).
Strictness also follows from strict concavity. Thus continuity of the
conditional raw mean does not exclude mixing of its height distribution
or loss in its concave resolvents.

A zero-entrance bounded-upper-source variant is

    Ftilde_n(t)=(t/T)F_n(t).

It is nonnegative, vanishes at t=0, and
0<=G Ftilde_n=(1/T)F_n<=2/T. It has the same terminal distribution.
This variant has a two-sided uniformly bounded source as well.

## V3. What a UNIFORM global future-buffer bound does prove

Fix b>0. Suppose F_n is globally bounded by |F_n|<=M on
[0,T+b] times all phase space and |G F_n|<=A there, with the same
constant isotropic row k. The constants M,A,b are independent of n.
Then for all 0<=t<=T, all phase z, and 0<|w|<=1/2,

    |F_n(t,z+(0,w))-F_n(t,z)| <= C_(M,A,b) omega_sigma(|w|), (V6)

where

    omega_sigma(r)= r^sigma                    if sigma<1,
                    r(1+|log r|)              if sigma=1,
                    r                         if sigma>1. (V7)

In particular,

    sup_(n,t,z) integral_(|w|<r)
               |Delta_w F_n(t,z)|^2 nu(dw) ->0.       (V8)

More explicitly the bound is C r^sigma below order one,
C r(1+|log r|)^2 at order one, and C r^(2-sigma) above order one.

This is a uniform GLOBAL amplitude hypothesis on a genuine future
buffer. A bound only on the entrance expectation is different, as FHD35
shows. A one-sided upper source is also different, as IVD35 shows.

## V4. The semigroup modulus reduces the proof to one calculation

Let P_s be the constant kinetic semigroup. For any bounded f,

    ||P_s f(z+(0,w))-P_s f(z)||_infinity
        <=C||f||_infinity min(1,|w|s^(-1/sigma)).      (V9)

For g_n=G F_n, the exact backward Duhamel identity is

    F_n(t)=P_b F_n(t+b)-integral_0^b P_s g_n(t+s)ds.   (V10)

Apply V9 to each term. The terminal part is bounded by
CM min(1,|w|b^(-1/sigma)); the source part by

    CA integral_0^b min(1,|w|s^(-1/sigma))ds.

Splitting at s=|w|^sigma gives precisely V6–V7. Squaring and integrating
against the stable radial measure gives V8, with the displayed powers.
All original large receivers remain in V10; the argument has not
truncated the equation.

## V5. Direct Gaussian-clock proof of V9

Let alpha=sigma/2. A positive alpha-stable clock S has Laplace transform
E exp(-lambda S_t)=exp(-c t lambda^alpha). Brownian motion at that
independent clock has characteristic function exp(-c' t|xi|^sigma);
choosing its constants gives the required isotropic stable velocity.
The joint kinetic characteristic function, or stochastic integration
against the same clock, gives the same full kinetic process.

Conditional on the clock, the phase increment is Gaussian with covariance
a positive constant times

    Q_s=integral_0^s [(s-r)I;I][(s-r)I;I]^T dS_r.     (V11)

Choose disjoint clock intervals [0,s/4] and [3s/4,s], and denote their
clock masses by S_1,S_2. For every pair of vectors (a,b), the separated
intervals imply

    integral_0^s |(s-r)a+b|^2dS_r
        >=c min(S_1,S_2)(s^2|a|^2+|b|^2).            (V12)

For example, average the two-point inequality over one point in each
interval; their separation is at least s/2. This proves V12 even when
the clock masses are atomic.

By stable scaling S_j has the law s^(2/sigma)U_j, with independent
strictly positive U_j of fixed law. Every negative moment is finite:

    E U_j^(-p)
      =(1/Gamma(p)) integral_0^infinity
                   lambda^(p-1) E exp(-lambda U_j)dlambda
      <infinity, p>0.                                (V13)

The same holds for min(U_1,U_2). An initial velocity shift w becomes
the final phase shift (s w,w). The L1 change of a Gaussian under a
shift h is bounded by C min(1,|Q^(-1/2)h|). V12 therefore bounds its
conditional change by
C min(1,|w|s^(-1/sigma)min(U_1,U_2)^(-1/2)).
Average, using V13, to obtain V9. This proof uses no smoothness of a
source row beyond the stated constant isotropic setting.

## V6. Research implication and scope

The exact zero-source family V1 shows that even globally bounded heights
and two-sided bounded sources can retain terminal vertical height noise.
It does not have a uniform future buffer beyond its terminal layer.

The stronger buffered global-amplitude hypotheses give V8 and rule out
that small-mark mechanism. They do not follow from the native normalized
height estimates. A finite initial expectation, a one-sided birth budget,
and a uniform bound on bounded resolvents are not interchangeable with
the global amplitude bound M.

This diagnostic justifies keeping genuine singular height activity in
the augmented-current construction until its actual source or a stronger
buffered estimate eliminates it. It provides no spatial communication
for phase-dependent rough rows and no target counterexample.
