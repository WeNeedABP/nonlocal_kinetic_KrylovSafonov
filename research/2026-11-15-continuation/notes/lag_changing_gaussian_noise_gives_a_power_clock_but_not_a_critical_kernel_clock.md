# Changing kinetic Gaussian noise gives a power clock, not a critical kernel clock

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **CGN**, version 1.
Status: complete actual-path current estimate and a scoped sharpness
calibration. The native Holder target remains unresolved.

Use LHP version 3, blob
`47f27f763fd1cfae249dba6c43cf58dc963b0416`, and NAC version 1,
`c9b0b816d5b5c5f0eb01eca99861205b1e8a981f`. In particular the law is
the SAME full natural Q^g continuation, with its original increment-even
row q, canonical ground drift, compact causal FIRST-birth position/time
gate, exponential first velocity receiver, and recorded actual large
jumps. Every later jump and every later exit remains present. The
small generator acts at the ORIGINAL physical (t,X,V), not at an
independently restarted or averaged state.

The change here is entirely in the independent auxiliary observation
noise. Its positive parameter heat is kept exactly. It can be combined
with the full actual small receiving current, uniformly in the polynomial
degree, but the resulting clock has order 1/tau. A pointwise kernel
argument cannot improve that order for the Gaussian family below.

## 1. A concrete covariance schedule with the native fine scale

Fix a0,delta>0 once and for all, and write

    B_tau=(tau Id, Id)^transpose,
    a(tau)=a0 tau^(2/sigma-1),
    Sigma(tau)=diag(0,delta^2 Id)
                   +2 int_0^tau a(s) B_s B_s^transpose ds.       (CGN1)

Thus Sigma'=2a B_tau B_tau^transpose. All blocks are scalar multiples
of Id. Put

    A=a0 sigma/(sigma+1),
    B=2a0 sigma/(sigma+2),
    C=a0 sigma.

The block matrix is exactly

    Sigma(tau)=[ A tau^(2+2/sigma)    B tau^(1+2/sigma) ]
               [ B tau^(1+2/sigma)  delta^2+C tau^(2/sigma) ]
                                                    tensor Id. (CGN2)

Here AC-B^2=a0^2 sigma^4/[(sigma+1)(sigma+2)^2]>0. Consequently
Sigma is positive definite for every tau>0, although its spatial block
vanishes at zero. Let G_tau be an independent centered Gaussian with
this covariance. On the actual LHP corrected coordinates observe

    O_tau=(H_t, F_tau, D_tau),
    F_tau=X_t^o+tau V_t^o+(G_tau)_F,
    D_tau=V_t^o+(G_tau)_D,             t=T-tau.        (CGN3)

The whole covariance family is prescribed independently of q, the bit,
the phase, and the jump record. No information from the future is used
to choose it. A small physical mark w still shifts the two real output
coordinates by B_tau w. A large physical mark only appends the actual
record and leaves their corrected centers unchanged.

The original ballistic spatial observation can still be recovered as

    F_tau+C_T(H_t)=X_t+tau V_t+(G_tau)_F.             (CGN4)

Its auxiliary spatial standard deviation is sqrt(A) tau^(1+1/sigma).
After increasing the fixed starting logarithmic scale, this is at most
tau. Hence the very same native fine classifier used in LHP/LFB applies;
the added D coordinate and the record can only decrease unrestricted
Bayes risk. In particular its constant logarithmic fine budget is
preserved. The correlation between the two Gaussian components does not
alter this assertion about their spatial marginal.

LHP's corrected exponential moment and the uniformly bounded covariance
on 0<tau<=H give exponential moments of (F_tau,D_tau). At each positive
tau, every nonzero history fiber has positive observation density.
Therefore the joint polynomial projections with arbitrary measurable
history coefficients remain well defined and dense. Denote their
homogeneous squared risks by E_N(T,tau). Then

    0<=E_N<=M_t(1)/4,
    E_N downarrow B(I | H_t,F_tau,D_tau).             (CGN5)

On each compact positive tau interval, fixed-degree differentiation and
all integrations are justified by LHP13a's finite-dimensional Gaussian
operator-norm argument after the invertible covariance change of
variables. Its constants may depend on N and the minimum tau. The
estimates below, in contrast, do not depend on N.

## 2. The exact changing-noise ledger

Let p_N be the joint polynomial minimizer and let

    Bgrad_tau=tau grad_F+grad_D.

Along the genuine characteristic the deterministic transport of the
centers cancels exactly as in LHP. Differentiating the Gaussian
covariance contributes

    a(tau) E Delta_(Bgrad_tau) (I-p_N)^2
                  =2a(tau) E |Bgrad_tau p_N|^2.      (CGN6)

Indeed the derivative of the Gaussian density is a(tau) Delta_(Bgrad_tau)
of that density. Gaussian integration by parts transfers it to the
polynomial loss. The other term in its second derivative is
-2a E[(I-p_N) Delta_(Bgrad_tau)p_N], which is zero by the joint polynomial
normal equations, separately on each history: the displayed second
derivative is still an admissible polynomial of degree at most N.
No sign is changed by this projection identity. CGN6 is NONNEGATIVE.

Let J_(N,sm) be LHP15 with the new Gaussian auxiliary law, including
the full canonical natural drift and all compensated marks |w|<=1.
The exact same large-history argument gives an upper cost C E_N,
while all incoming longer-history losses are nonnegative. With the
literal first-birth source loss S_N retained, the full upper ledger is

    dE_N <= [J_(N,sm)+2a E|Bgrad_tau p_N|^2+C E_N]dtau
                                                    -S_N dtau. (CGN7)

In particular one may not substitute a variable noise scale in NAC8
and omit CGN6. Nor may one retain an additional favorable large physical
receiving form after those same marks have been recorded.

## 3. Combine the positive heat with actual small receiving marks

Write K_tau(o) for the centered 2d-dimensional Gaussian density of
covariance Sigma(tau), and define the scalar kappa by

    B_tau^transpose Sigma(tau)^(-1) B_tau=kappa(tau) Id.

Direct inversion of the two blocks gives

    kappa(tau)=tau^(-2/sigma)
       [delta^2+(C-2B+A)tau^(2/sigma)]
       /[A delta^2+(AC-B^2)tau^(2/sigma)].            (CGN8)

Thus kappa~A^(-1)tau^(-2/sigma) as tau tends to zero. In particular

    kappa^(sigma/2)~A^(-sigma/2)/tau,
    a kappa/kappa^(sigma/2)<=C_(a0,delta,H,sigma).    (CGN9)

Fix an actual sender and history and an output o minus its corrected
center. Define its d-dimensional Gaussian score coordinate

    r=B_tau^transpose Sigma(tau)^(-1)o/sqrt(kappa).

All remaining Gaussian coordinates are immaterial to the following
ratios. The complete covariance derivative is

    partial_tau K_tau(o)/K_tau(o)
                          =a kappa (|r|^2-d).       (CGN10)

For the physical generator, put G(v)=g(v)K_tau(o-B_tau(v-V)), with
o measured from the sender V. The Student ground satisfies
|grad log g|<=C_g and D^2 log g>=-C_g Id. Its relative small generator
is bounded. The original q is even in w at this sender. Therefore

    L_(q,sm)G(V)/G(V)=int_[|w|<=1] q(w) P(w)nu(dw),
    P(w)=[G(V+w)+G(V-w)]/[2G(V)]-1.                 (CGN11)

The paired logarithmic Hessian estimate used in NAC gives

    P(w)>=exp[-(C_g+kappa)|w|^2/2]-1.

Consequently the integral of the negative part of P is at most
C(1+kappa)^(sigma/2), including every small mark. This follows by
the exact radial split at (1+kappa)^(-1/2), not by dropping an
annular or tail part of the small kernel.

Suppose first that kappa>=4. On the rescaled annulus

    u=sqrt(kappa)w,
    1<=|u|<=2,       r.u>=|r|/2,

one of the Gaussian receiving ratios is exp(r.u-|u|^2/2). The
corresponding ground ratio is at least exp(-C_g), since |w|<=1.
For r=0 choose any fixed direction for the annulus. Its nu measure
in u is a positive structural constant, and the physical mark
measure is kappa^(sigma/2)nu(du). It follows that

    int P_+(w)nu(dw)
          >=kappa^(sigma/2)[c exp(|r|/2)-C].

Using q>=lambda on the positive part and q<=Lambda on the negative
part in CGN11 gives the uniform receiving lower bound

    L_(q,sm)G(V)/G(V)
          >=kappa^(sigma/2)[c exp(|r|/2)-C].          (CGN12)

This uses an actual subset of the full original small kernel. It does
not manufacture a second physical receiving law. All other marks were
retained in the negative-part bound just proved.

Restore the exact natural generator, including its canonical drift,
by the ground identity

    L_(small,Q^g)K
         =g^(-1)L_(q,sm)(gK)-K g^(-1)L_(q,sm)g.

Its final potential is bounded. Combining CGN9--12 and the elementary
boundedness above of C|r|^2-c exp(|r|/2) yields

    [partial_tau K_tau-L_(small,Q^g)^V K_tau]/K_tau
                                           <=C/tau+C.           (CGN13)

The constants are independent of the output, the physical phase,
history, native index, and polynomial degree. For the remaining compact
tau interval where kappa<4, kappa has a positive minimum. Use instead
a fixed physical conical annulus 1/2<=|w|<=1 in CGN11. Its receiving
bound is c exp(c_H|r|)-C, its negative part is bounded, and a kappa is
bounded. This proves the same estimate, with enlarged structural
constants, on the entire fixed 0<tau<=H strip.

Multiply CGN13 by the nonnegative fixed-predictor squared loss and
integrate the FULL observation and actual phase/history measures.
The Gaussian heat and physical generator commute with these integrals
at each positive minimum floor by the fixed-degree domination already
stated. The polynomial envelope theorem and CGN6 identify the result as

    J_(N,sm)+2a E|Bgrad_tau p_N|^2 <=(C0+C1/tau)E_N,
                                                     EVERY N.  (CGN14)

Absorbing the bounded history cost, the complete actual ledger becomes

    dE_N <=(C0+C1/tau)E_N dtau-S_N dtau.             (CGN15)

There is no independence assumption about the actual small row, the
old velocity, or the recorded skeleton in this proof. The original
evenness is used only at its genuine sender inside CGN11.

## 4. A genuine positive old coarse face and the power comparison

For completeness one can obtain the coarse floor from the integrated
compact-color birth input NCM1 alone, without a new pointwise-in-birth-
time color premise. The actual natural large-mark intensity is bounded
above by C. Its no-large-jump survival probability over any interval
of length at most H is therefore at least exp(-CH). This follows
from the killed survival inequality, or from domination by a constant
rate proposal process; it does not assume independence of the small
row and the state.

At every old time t after the retained birth strip, the EMPTY recorded
history thus has mass at least c>0 of EACH color. LHP's corrected
exponential moment allows one fixed compact phase set to retain at
least c/2 of each of these two empty-history colors. The estimate is
inside the full law and does not delete any later path from it.

Choose one structural positive coarse lag tau_c and an admissible
positive-length horizon interval such that T-tau_c is in this old
time strip. On compact phase centers and a common bounded output ball,
the Gaussian K_(tau_c) has a strictly positive lower bound. Both color
output densities on the EMPTY history therefore exceed the same
positive constant there. Their homogeneous Bayes risk, and hence
every polynomial risk, is bounded below:

    E_N(T,tau_c)>=c_coarse>0,             EVERY N.    (CGN16)

On 0<tau<=tau_c the physical time remains after the birth strip.
The literal source is zero there, while it is still retained with
the correct sign in the complete ledger CGN15. Its integrating factor
on this interval is

    omega(tau)=exp(-C0 tau) tau^(-C1).

Therefore the true coarse face CGN16 gives

    E_N(T,tau_f)
       >=c_coarse exp[-C0(tau_c-tau_f)]
                           (tau_f/tau_c)^C1,
                          0<tau_f<=tau_c, EVERY N.  (CGN17)

Passing N to infinity in CGN5 proves the same lower bound for the
ACTUAL recorded-jump Bayes experiment CGN3. Its horizon-integrated
form follows on the same fixed positive-length interval. Thus this
changing-noise comparison improves NAC's fixed-floor lower scale
exp(-C epsilon^(-sigma)) to a power of the observation lag.

The resulting lower profile is integrable against d tau/tau at zero.
It is consequently consistent with the preserved CONSTANT native
fine budget. It does not close the research target.

## 5. A rigorous obstruction to a critical pointwise kernel clock

The order in CGN13 cannot be improved to o(1/tau) by a pointwise
kernel supersolution bound for this covariance family, for ANY fixed
a0,delta>0. This assertion is about that proposed kernel inequality;
it is not a claim about the sign of the optimized current of an
arbitrary actual native population.

First use a constant original row q=lambda and the ungrounded small
generator. Evaluate at an output with score coordinate r; for example
o=B_tau r/sqrt(kappa). The symmetric receiving ratios give exactly

    L_(lambda,sm)K_tau(o)/K_tau(o)
       =lambda kappa^(sigma/2) F_(d,sigma)^(sqrt(kappa))(r),

    F_(d,sigma)^(R)(r)
       =int_[|u|<=R]
          [exp(-|u|^2/2)cosh(r.u)-1]|u|^(-d-sigma)du.  (CGN18)

As R tends to infinity these functions converge locally uniformly
in r to F_(d,sigma)(r). The small-u second-order cancellation and
the full Gaussian far tail justify that limit. Equations CGN8--10
give, locally uniformly in r,

    tau [partial_tau K_tau-L_(lambda,sm)K_tau]/K_tau
       -->G(r),
    G(r)=(1+1/sigma)(|r|^2-d)
                         -lambda A^(-sigma/2)F_(d,sigma)(r).   (CGN19)

The partial derivative in this formula is the covariance derivative
at fixed output, evaluated afterwards at the displayed output point;
it is not the total derivative of the tau-dependent evaluation curve.

Let phi_d be the standard Gaussian density on R^d. Then

    int phi_d(r)F_(d,sigma)(r)dr=0,
    int phi_d(r)G(r)dr=0.                            (CGN20)

For an explicit Fubini justification, the L1 norm of the centered
Gaussian second difference is at most C min(|u|^2,1). Integrating
this against |u|^(-d-sigma)du is finite for 0<sigma<2. Each Gaussian
translate has the same integral, giving the first identity. The
second uses the Gaussian second moment d.

Moreover G is strictly negative for all sufficiently large |r|.
Indeed the negative part of the integrand defining F is bounded by
1-exp(-|u|^2/2), with a finite integral independent of r. Restricting
its positive part to a fixed-radius ball about u=r gives

    F_(d,sigma)(r)
          >=c exp(|r|^2/2)|r|^(-d-sigma)-C,
                                                |r| sufficiently large.

This outgrows the quadratic term in G. The continuous function G
cannot therefore be nonpositive everywhere and still have the zero
Gaussian mean CGN20. There is a finite r_* with G(r_*)>0. Hence
for all sufficiently small tau, at corresponding outputs,

    [partial_tau K_tau-L_(lambda,sm)K_tau]/K_tau
                                                    >=c_*/tau. (CGN21)

The same calibration is valid for the actual natural ground at the
physical sender V=0. The original radial Student ground is even,
its canonical drift vanishes there for the constant original row,
and g(w)/g(0)-1=O(|w|^2). At a fixed score r_*, every Gaussian
receiving ratio is at most exp(|r_*|^2/2). Thus the difference between
the natural small generator and the ungrounded one in CGN21, divided
by K_tau, is bounded by

    C_(r_*) int_[|w|<=1]|w|^2 nu(dw)<infinity,

uniformly in tau. It does not change the c_*/tau obstruction. The
actual full large-mark history cost is also bounded and cannot do so.
No large physical tail was removed in deriving the actual ledger.

A concrete calibration is d=sigma=lambda=a0=1, with arbitrary fixed
delta>0. Here A=1/2 and
F_(1,1)(0)=-sqrt(2pi), by a one-dimensional integration by parts.
Thus G(0)=2sqrt(pi)-2>0 already at the centered output.

In particular there is no uniform pointwise bound with clock
C+C/[tau log(1/tau)], nor with any o(1/tau) clock. This does not rule
out a sharper SIGNED INTEGRATED inequality for the synchronized native
bit and its actual paid work. Such an improvement must use information
not present in the positive-kernel estimate CGN13. The present Gaussian
schedule supplies a complete power-clock comparison, and locates its
exact limitation.

