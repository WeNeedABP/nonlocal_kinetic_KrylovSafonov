# Reference square-root energy and a paid fixed-output bridge

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **RBE**, version 1.
Status: proved auxiliary identities and estimates; exact-file audit requested.

The full K-reference change of the physical generator can be paid WEAKLY
by the existing full quadratic work of the SAME native field. The proof
uses the square-root energy of K and BOTH its sending and receiving
weights. It does not require the generally much worse chi-square cost
of the full K ratio. A genuine conservative fixed-output Doob law exists
on every positive fine prefix. Its terminal k selection, normalization,
and source terms remain explicit; no current closure or new fine budget
for a correlated feedback population is inferred.

## RBE1. Exact inputs and native quantities

Use IRA/RKP's unchanged original population M_t with immutable I,
full original increment-even row q in [lambda,Lambda], native ground
g(v)=<v>^(-d-sigma), and nu(dw)=|w|^(-d-sigma)dw. Put

    t=T-tau,     a=A tau,     z=log(tau_*/tau)>1,
    W=V+y,       F=X+tau W+epsilon Z,
    dN=z^(-1)g(V)K_a(y)k(W)h(F)dM_t dy dP_Z.             (RBE1)

Here A is fixed structurally, epsilon is fixed along a characteristic,
and k,h are IRA's bounded positive terminal/output weights. The estimates
below also work for LGR's bounded logarithmic k whenever its already
proved normalized mass bound is used. Keep every reference and physical
tail. Write

    Q^g(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    Gamma_g B(t,x,v)
       =int Q^g(t,x,v,w)[B(t,x,v+w)-B(t,x,v)]^2 nu(dw).  (RBE2)

Take B to be the SAME native classical harmonic field U, or one of the
same classical Bellman fields, with its established nonnegative work
bound

    int g(V)Gamma_g B dM_t dt <=C d_j.                  (RBE3)

The fixed horizon averaging only changes C. Here d_j is the original
linear native defect, tending to zero in the prescribed order. No new
field regularity or modulus is assumed. All identities may first be
read at the fixed smooth native stage and finite physical cutoff.

The precise previously read inputs are RKP v1
`d2e192bdf1acc218c770f314434f07260a7b53a8`, IRA v1
`7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`, and NLA/NGB v2
`a0b78dd9cf86ae5c47327a3028c7754b878fd8e9` /
`2c07b3240b5265ba83bfe59e03f373e114d57ef8`.

## RBE2. The complete square-root reference energy is finite

Let psi_a(y)=sqrt(K_a(y)). Stable scaling gives exactly

    K_a(y)=a^(-d/sigma)K_1(y/a^(1/sigma)).               (RBE4)

RKP1 implies

    K_1(y) asymp <y>^(-d),
    |grad psi_1(y)|<=C<y>^(-d/2-1).

Although int K_1 is infinite, the complete stable energy

    E_1=int_Rd int_Rd [psi_1(y-w)-psi_1(y)]^2
                                      nu(dw)dy          (RBE5)

is finite. To verify the tails rather than suppress them, split at
|w|=(1+|y|)/2. In the inner region the segment from y to y-w stays
at a comparable distance from the origin. Its contribution at y
is at most

    C<y>^(-d-2) int_(|w|<=(1+|y|)/2)|w|^2 nu(dw)
                                     <=C<y>^(-d-sigma),

which is integrable. In the outer region use the sum of the two
squared terms. The sending term has the same integrable bound.
For the receiving term change variables y'=y-w. The outer-region
condition implies |w|>=(1+|y'|)/3, so its integral is bounded by
C int K_1(y')<y'>^(-sigma)dy'<infinity. This proves RBE5.

Scaling both variables in RBE5 now gives the exact law

    E_a=int int [psi_a(y-w)-psi_a(y)]^2nu(dw)dy
                                             =E_1/a.   (RBE6)

This is a full-mark identity, not an inner-mark estimate or a claim
that K_a is a probability density.

## RBE3. Full weighted energy and two-sided receiving work

For fixed t,T,tau let the following integrals include M_t,Z,W,w.
Write y=W-V and Delta_w B=B(t,X,V+w)-B(t,X,V). Define

    E_K=z^(-1) int q(t,X,V,w)g(V+w)k(W)h(F)
                    [psi_a(y-w)-psi_a(y)]^2 nu(dw)dW dM_t dP_Z,

    E_B=z^(-1) int q(t,X,V,w)g(V+w)k(W)h(F)
                    [psi_a(y-w)+psi_a(y)]^2
                               (Delta_w B)^2 nu(dw)dW dM_t dP_Z.
                                                               (RBE7)

The bounds are

    E_K<=C[1+1/(a z)] int g(V)dM_t,
    E_B<=C int g(V)Gamma_g B dM_t.                     (RBE8)

For E_K on |w|<=1, g(V+w)<=Cg(V), while k,h are bounded.
Dropping only these positive bounded factors reduces the reference
integral to RBE6. On |w|>1, use

    [psi_a(y-w)-psi_a(y)]^2<=2[K_a(y-w)+K_a(y)].

IRA5 (or LGR3) bounds BOTH reference convolutions against k by Cz,
at the respective centers V+w and V. The full genuine large natural
rate satisfies

    int_(|w|>1)q(t,X,V,w)g(V+w)nu(dw)<=C g(V),

by the exact native Student convolution bound. This proves the first
line of RBE8 without discarding any large receiver.

For E_B use [psi'+psi]^2<=2(K'+K), and apply the same normalized
reference mass bound at V+w and V before integrating physical marks.
The factor (Delta_w B)^2 is independent of W. What remains is exactly
the ORIGINAL full Gamma_g B in RBE2. No new receiving-field work
potential, derivative of q, or comparison of two physical laws is used.

## RBE4. The FULL K drift is paid against any bounded test

For a displayed F,Z, put W=(F-X-epsilon Z)/tau. A physical velocity
jump keeps this total W fixed, so y changes to y-w. Define the
conservative frozen-parameter velocity operator A^(gK), including
its canonical compensated drift, by the full row

    Q^(gK)(w)=Q^g(w)K_a(y-w)/K_a(y).                   (RBE9)

Equivalently its difference from the native natural operator is

    C_K B:=(A^(gK)-A^g)B
       =int Q^g(w)[K_a(y-w)/K_a(y)-1]Delta_w B nu(dw).  (RBE10)

The derivative correction in the compensated drift is included in
this identity. It is not an original-even row and is not asserted
to lie in NGB's control ball.

Let chi be ANY measurable test with |chi|<=1. It may depend on the
immutable bit, the posterior, all latent variables, and the displayed
parameters. Multiplying RBE10 by RBE1 gives the exact numerator

    (K_a(y-w)-K_a(y))Delta_w B
       =(psi_a(y-w)-psi_a(y))
           (psi_a(y-w)+psi_a(y))Delta_w B.

Cauchy--Schwarz with RBE7 therefore proves

    |E_N[chi C_K B]|<=sqrt(E_K E_B).                   (RBE11)

Thus the full K ratio is paid weakly, not merely the square-root
Doob ratio. Estimating its chi-square cost K(K'/K-1)^2 first would
miss the receiving Gamma term and needlessly lose this bound.

For any nonnegative deterministic weight omega(T,tau), integration
and another Cauchy--Schwarz give the explicit form

    |int omega E_N[chi C_K B] d tau dT|
      <=C [int omega int g Gamma_g B dM_t d tau dT]^(1/2)
           [int omega(1+1/(A tau z))int g dM_t d tau dT]^(1/2).
                                                               (RBE12)

In particular, on a fine prefix tau_f<=tau<=H with bounded original
population mass, omega=1 and RBE3 yield

    |int E_N[chi C_K B] d tau dT|
                <=C sqrt(d_j[1+log(z(tau_f)/z(H))]).     (RBE13)

The endpoint is the logarithm of the fine logarithm. The exact
critical integrating factor must still be recorded when it is used:
for omega=z exp(-C tau), RBE12 gives the sufficient bound

    C z(tau_f) sqrt(d_j),                               (RBE14)

up to fixed coarse constants. RBE14, not RBE13, is the corresponding
weighted-prefix claim. Both vanish at each FIXED finite fine prefix
in the authorized native order. No uniform interchange with a growing
prefix is inferred from RBE14.

The same argument immediately gives

    int E_N Gamma_(gK) B d tau dT <=C d_j,              (RBE15)

because K_a(y)Q^(gK)(w)=Q^g(w)K_a(y-w), and its reference receiving
convolution is at most Cz. This retains the full transformed drift
and every large physical receiver.

## RBE5. A genuine conservative fixed-output law on a finite prefix

Fix T,F,Z and a positive floor tau_f. For t<=T-tau_f set

    H_0(t,x,v;F,Z)
       =tau^(-d)g(v)K_(A tau)((F-x-epsilon Z)/tau-v),
    W=(F-x-epsilon Z)/tau,     y=W-v.                  (RBE16)

Let D_q=partial_t+v.grad_x+L_q be the actual original backward
operator. Direct differentiation gives

    ell_0:=(D_q H_0)/H_0
       =(sigma+1)/tau * p_(A tau)(y)/K_(A tau)(y)
          +L_q^v[g(v)K_(A tau)(W-v)]/[g(v)K_(A tau)(y)].
                                                               (RBE17)

The factors are exact. The tau^(-d) Jacobian supplies dK/tau;
the ballistic transport supplies y.grad K/tau; together they are
sigma p/tau. The moving lower age supplies the remaining p/tau.
No output or reference-age face has been omitted.

Choose A as in RKP, so sigma+1-C_1/A>=0. Then

    ell_0>=-C_0.                                       (RBE18)

At the native smooth stage, H_0 is positive and globally bounded
on each positive prefix. Along any actual original path it and
its generator are locally regular. The process

    D_(s,r)=H_0(r,X_r,V_r)/H_0(s,X_s,V_s)
                       * exp[-int_s^r ell_0(u,X_u,V_u)du] (RBE19)

is a local likelihood martingale by Ito's formula. RBE18 bounds
it above by a finite deterministic constant for each fixed starting
state and prefix, using the global upper bound for H_0. It is
therefore a true martingale of expectation one. This defines a
genuine conservative time-inhomogeneous Doob law on that prefix.

Its physical position drift is still X'=V. Its full velocity row
is exactly RBE9; the drift in the usual cutoff convention is

    b^(gK)=int_(|w|<=1)w q(w)
       [g(v+w)K_a(y-w)/(g(v)K_a(y))-1]nu(dw).            (RBE20)

The integral is absolutely convergent by the fixed-prefix smooth
relative kernel and ground bounds. This is a finite-prefix
conservative law, not an original-even admissible control. F and Z
are fixed parameters. Between physical jumps,

    dW/dt=(W-V)/tau,

whereas a physical velocity jump changes y by -w and leaves W fixed.
No assertion of terminal coalescence or uniform W tightness as
tau tends to zero is made.

RBE19 also gives an exact domination useful for genuine future
occupation tests. Since exp(-int ell_0)<=exp(C_0 H), an initial
measure weighted by H_0(s) and a nonnegative test B_r obey

    H_0(s) E_Doob int_s^t B_r dr
                   <=e^(C_0H) E_original int_s^t H_0(r)B_r dr.
                                                               (RBE21)

This can be integrated in the original source, F and Z. Inserting
the positive terminal factor h(F)k(W_r)/z(r) makes the right side
the literal original IRA weighted occupation. If a different
normalization is placed on the initial source, its exact ratio
must be retained. This domination does not erase terminal k or
assert a constant native fine budget for a new bridge population.

## RBE6. Exact terminal selection, source, and pair ledger

Retain the terminal weight and normalization. For fixed F,Z let

    n_i(t,d x,d v;F,Z)
        =h(F)k(W)H_0(t,x,v;F,Z)M_(t,i)(dx,dv)/z(t).    (RBE22)

The Gaussian law of Z and Lebesgue law of F are understood. This
is exactly the original IRA measure after the reference change of
variables, not a newly continued native source.

In weak form its full forward equation is

    partial_t n_i=(A^(gK))^*n_i+ell n_i+b_i,

    ell=ell_0 + (W-V).grad log k(W)/tau -1/(tau z),      (RBE23)

where b_i is the literal original birth measure multiplied by the
same kernel and weights. In A^(gK) include the physical transport
V.grad_x. Multiplying by k(W) does not change its velocity jump
row because W is fixed under a physical velocity jump; it contributes
exactly the displayed transport/time potential. Its sign is not
discarded. The -1/(tau z) term is the forward derivative of 1/z.

For a native U harmonic before its fixed future reward, its drift
under this law is C_K U. RBE13--15 pay that drift weakly and its
quadratic jump work under the ORIGINAL weighted ensemble. For a
Bellman field add its existing native curvature work. No unproved
instantaneous receiving trace is used in this statement.

For completeness, form the exact two-copy measure

    Pi=n_0(dz_0,F)n_1(dz_1,F)/p(F),
    p_i(F)=int n_i,      p=p_0+p_1.

Let bar_ell(F)=sum_i int ell n_i/p and s_i(F)=int b_i,
s=s_0+s_1. Its FULL fixed-output equation is

    partial_t Pi=(A_0^(gK)+A_1^(gK))^*Pi
        +[ell(z_0,F)+ell(z_1,F)-bar_ell(F)]Pi
        +[b_0 n_1+n_0 b_1]/p -[s(F)/p(F)]Pi.           (RBE24)

The products use independent latent coordinates at the SAME output.
This identity first holds with finite smooth cutoffs and then in
weak form. The last negative term is the derivative of the source
part of the denominator. Integrating the source line gives exactly
sum_i r_i(F)^2 s_i(F), the original Brier source face. Integrating
the potential line gives sum_i int r_i(F)^2 ell n_i. Hence reversing
time recovers IRA/RKP's exact risk ledger, with the complete ground
reaction and lower face.

In this fixed-output representation the common-core Jensen form
from BCP is encoded in the kernel/potential ledger. It must not be
subtracted a second time. Conversely, reverting to the moving-output
representation must retain that favorable Jensen form rather than
estimate the posterior denominator scores absolutely.

Equation RBE24 is an exact correlated-pair equation, not an
autonomous conservative law for Pi: its potential and source line
are displayed, and the two original colors may have different
conditional physical rows. A proposed dynamically balanced child
population must still prove its own native fidelity and fine budget.
In particular keeping a static output tag instead of resampling
the original reference is not known to preserve IRA's displacement
estimate. The remaining terminal-ground reaction is not paid by
RBE12 merely because a bounded posterior test is allowed there.

## RBE7. Provenance and next executable test

The author derived the square-root energy and the weak full-K
factorization; /root requested the actual fixed-output construction.
Independent_route separately identified the positive domination
RBE21 and warned that the reference-tail bridge need not coalesce.
The exact two-copy ledger continues BCP v1
`0e45c9f2b441592c7095ef49ecd4ad0278c4c13b`.

The concrete next test is to combine the paid fixed-output drift
with a genuine same-posterior source-to-descendant identity, while
retaining the external k potential and its initial and terminal
faces. Replacing that identity by the exact total risk balance
would add no new estimate. No resolution of the authoritative
Holder target is claimed here.
