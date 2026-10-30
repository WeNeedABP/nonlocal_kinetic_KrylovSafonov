# A true bounded martingale does not give uniform source control after soft scalarization

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: exact auxiliary construction, author checked; independent audit pending.
This is a one-branch finite-horizon diagnostic. It has NO second unit-height
anchor and is NOT an ancient sharp failure profile or a target counterexample.

The purpose is specific: test whether exact original martingality, a global
near-zero range, a small-exponent sharp modulus, and an available hard-sign
law with O(alpha) absolute curvature automatically improve CER's source
cost uniformly as its soft-sign threshold alpha L m0 grows. They do not.
The missing two-anchor/ancient structure remains a possible extra input.

## RSG1. Bounded smooth terminal data with a large multiscale L1 generator budget

Work in one velocity dimension and fix 0<sigma<2, T>0 and a rate b>0.
Use the generator

    L0 f(v)=PV int [f(v+w)-f(v)] |w|^(-1-sigma)dw,
    L0 exp(i n v)=-c_sigma |n|^sigma exp(i n v).

Let torus integrals use normalized Haar measure dv/(2pi). Choose a fixed
odd integer B>=5 with B^sigma>2, and a fixed integer J sufficiently large
that 2/(b c_sigma B^((J+1)sigma))<=T. Put n_j=B^(J+j).

For N>=1 let S_N(v)=sum_(j=1)^N cos(n_j v). Orthogonality gives

    int S_N^2=N/2,
    int S_N^4=(3/4)N^2-(3/8)N <=(3/4)N^2.             (RSG1.1)

For the fourth moment, a zero sum of four signed frequencies can only
consist of opposite pairs: one largest power cannot be cancelled by
three smaller ones when B>=5, and the remaining multiplicity cases
give exactly the pairings. This proves the displayed formula directly.

Holder interpolation yields

    int |S_N| >= (int S_N^2)^(3/2)/(int S_N^4)^(1/2)
                 >=sqrt(N/6).                          (RSG1.2)

Choose a finite K_N sufficiently large and set

    g_N(v)=[1+tanh(K_N S_N(v))]/2.

This is smooth, periodic, and takes values strictly between zero and one.
Dominated convergence as K_N increases, together with int S_N=0, permits
the choice

    sum_(j=1)^N ghat_N(n_j)
       =int g_N S_N >=sqrt(N)/(4sqrt(6)).              (RSG1.3)

The coefficients are real because g_N is even. They need not each be
positive; their sum of absolute values is at least the displayed sum.

Let P_s^b be the additive stable velocity semigroup with generator b L0.
On the disjoint intervals

    I_j=[(b c_sigma n_j^sigma)^(-1),
                      2(b c_sigma n_j^sigma)^(-1)] subset (0,T),

the n_j Fourier coefficient gives

    ||L0 P_s^b g_N||_L1 >=
        c_sigma n_j^sigma exp(-b c_sigma n_j^sigma s)
                                      |ghat_N(n_j)|.

Integrating on I_j and summing proves

    int_0^T ||L0 P_s^b g_N||_L1 ds
          >=e^(-2) b^(-1) sum_(j=1)^N |ghat_N(n_j)|
          >=c_(b,sigma,T) sqrt(N).                    (RSG1.4)

The constant can be taken e^(-2)/(4b sqrt(6)); the fixed shift J only
places all intervals inside the prescribed horizon.

## RSG2. An exact original martingale with arbitrarily small range

Fix strict 0<lambda<Lambda, take b=lambda and m=(lambda+Lambda)/2,
and put a=Lambda/2 as in CER. Let V be the real additive b-stable law
with V0 uniform on one period [0,2pi], and X_t=X0+int_0^t V_s ds,
with X0=0. The periodic velocity projection remains Haar at every time.
Set the sole initial tag I=0 and define, for 0<=t<=T,

    U_(alpha,N)(t,x,v)=alpha P_(T-t)^b g_N(v).          (RSG2.1)

Then U(t,Z_t)=E[alpha g_N(V_T)|F_t] is a TRUE bounded martingale,
and 0<=U<=alpha everywhere. Its original source is zero and its
martingale bracket has expectation at most alpha^2. All original
stable phase beta moments, for beta<min(1,sigma), are uniform in N.

Let C_N>=1 bound the velocity Lipschitz norm of every P_s^b g_N,
0<=s<=T. The global same-time alpha-Holder seminorm of U is at most

    alpha C_N^alpha.                                  (RSG2.2)

This follows by interpolating the bounds alpha and alpha C_N|v-v'|.
Choose alpha_N down to zero so that alpha_N log C_N<=1 and
e alpha_N<=1. The resulting fields have the sharp upper seminorm
at most one required for this diagnostic, and are constant in position.
Their range/overshoot bounds are stronger than a generic near-bit bound.

These fields are only defined on the chosen finite horizon. No ancient
homogeneous extension, unit-separated second anchor, or nontrivial
immutable spatial partition is supplied.

## RSG3. Actual soft rows approach a scalar rate but pay growing source variation

Write g_(N,t)=P_(T-t)^b g_N and m0(w)=min(1,w^2). The CER soft row with
threshold alpha L m0, for I=0, is

    q_(N,L)(t,v,w)
       =m-a H(D_w g_(N,t)(v)/(L m0(w))).               (RSG3.1)

Alpha has cancelled from this formula. Since g_N is smooth and bounded,
there is a finite C_N' such that

    |D_w g_(N,t)(v)|<=C_N' m0(w)

uniformly in t,v,w. For L>C_N', H is exactly linear, so

    q_(N,L)=m-(a/L)D_w g_(N,t)(v)/m0(w).              (RSG3.2)

For every fixed N these are continuous state rows, increment-even, and
converge uniformly over t,v,w to m as L tends to infinity. For sufficiently
large L they even lie inside the ORIGINAL fixed interval [lambda,Lambda].

Conservative actual laws exist from the same initial probability. One
direct construction replaces sufficiently small marks by the scalar
baseline, interlaces the remaining finite-rate state-dependent proposals,
and passes to a path/control limit. The compact-test generators are
continuous in (t,v), their omitted small-mark second moments vanish
uniformly, and the stable moment/tightness bounds are fixed. This is the
same elementary actual-law compactness interface used in MRP/BCS, here
with smooth state dependence. No arbitrary-Borel existence assertion is
needed.

Every such law tends to the additive rate-m law as L tends to infinity
at fixed N. For example its symbol discrepancy from m is bounded by
C_N'' L^(-1)|eta|^sigma; LFC with scalar reference and the expected
top-order term proves convergence of every characteristic, uniformly in
time and frequency. Fixed continuous periodic time-velocity tests then
converge by finite trigonometric approximation. The additive rate-m
periodic velocity marginal is Haar because its initial marginal is Haar.

Under the actual q_(N,L) law the EXACT source of U is the continuous
finite-variation drift

    G_(alpha,N,L)(t,v)
       =alpha(m-b)L0 g_(N,t)(v)
          -(a alpha/(2L)) int [D_w g_(N,t)(v)]^2/m0(w) nu(dw). (RSG3.3)

The squared-difference integral is bounded and continuous for fixed N:
its integrand is at most (C_N')^2 m0(w), an integrable majorant.
Therefore, as L tends to infinity at fixed N,

    alpha^(-1) E_(q_(N,L)) int_0^T |G_(alpha,N,L)(t,V_t)|dt
       -> |m-b| int_0^T ||L0 P_s^b g_N||_L1 ds
       >= c sqrt(N).                                  (RSG3.4)

The convergence and lower bound are independent of alpha. Choose L_N
sufficiently large to retain half that lower bound, then choose alpha_N
as in RSG2. This gives actual laws with

    E TV(source of U_(alpha_N,N)) >=c alpha_N sqrt(N). (RSG3.5)

Clipping does nothing because 0<=U<=alpha_N<1. Hence the same lower
bound is the clipped-field source variation. Both the global near-bit
deficit and the original true martingale remain as stated, yet there
is no uniform O(alpha) new-source bound as the soft threshold grows.

Likewise the full absolute curvature under these near-scalar laws is
at least twice the expected |L0 U| integral, and is >=c alpha_N sqrt(N)
after increasing L_N if necessary. Thus it is not legitimate to retain
TSC's O(alpha) curvature budget unchanged after this law replacement.

The soft-law quadratic jump energy can nevertheless stay uniformly
O(alpha^2). Under the additive rate-m law, the Haar identity and the
original rate-b heat equation give exactly

    E_m int_0^T Gamma_m U(t,V_t)dt
       =(m/b) alpha^2 [||g_N||_2^2-||P_T^b g_N||_2^2]
       <=(m/b) alpha^2.                               (RSG3.6)

For fixed N, Gamma_(q_(N,L)) g_(N,t) is a bounded continuous periodic
test converging uniformly to Gamma_m g_(N,t), by the bound
|g(v+w)-g(v)|^2<=C_N min(1,w^2). The occupation convergence already
proved therefore transfers (RSG3.6), up to a harmless additive
alpha^2, after increasing L_N once more. Thus the actual soft-law
martingale bracket is <=(1+m/b)alpha_N^2 while its source variation
has the diverging ratio in (RSG3.5). Small quadratic energy does not
repair that source estimate either.

## RSG4. A hard-sign law with the original curvature budget is also available

For EACH same field, apply the TSC finite-annulus sign control to its
original exact rate-b martingale. The global range is [0,alpha], its
initial mean is alpha/2, and its one tag is retained. The controlled
nonnegative deficit is a supermartingale, giving

    E A_T<=alpha/2,
    E int_0^T int |D_w U|nu(dw)dt<=C alpha

under the actual hard-sign limit law, with structural constants independent
of N. Boundedness makes the range/uniform-integrability argument especially
simple. Consequently an actual law WITH full O(alpha) curvature can coexist
for this same smooth field with the soft near-scalar laws in RSG3, whose
source and curvature constants diverge. They are different laws.

## RSG5. Exact obstruction and remaining extra structure

The construction rules out a uniform alpha-preserving soft-scalarization
estimate based solely on exact original martingality, a near-zero global
range, a small-exponent modulus, and the existence of a hard-sign actual
law carrying the O(alpha) curvature clock. Its failure is quantitative
and is realized by actual uniformly stable kinetic laws, not only by a
pointwise algebraic example.

It does NOT rule out a stronger theorem using the complete ancient
two-anchor sharp family. Those hypotheses are absent here and could
exclude the terminal multiscale layers that create (RSG1.4). Nor is it
a failure of the classical regularity target: all coefficients used
here are position-independent, and the field has vanishing amplitude.

For the primary research route, a successful improved tradeoff must use
precisely such additional structure, or a source cancellation adequate
for the fixed-scale classifier without claiming small total variation.
