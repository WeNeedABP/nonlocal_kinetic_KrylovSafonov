# Matched joint stable observation and a coevolving terminal weight

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **MSO**, version 1.
Status: written exact observation-current reduction with native source/fine
faces; independent audit requested. The residual covariance is UNPAID.

The new choice is an actual constant-row kinetic future observation. Its
terminal velocity weight evolves with that reference future. This cancels
one common physical channel exactly, including its ground terms and tails.
It does not silently discard a variable-noise current.

## 1. Actual population, reference noise, and observation

Keep JBP/HBA's ORIGINAL finite common-time population M_t on (x,v,I),
with immutable I in {0,1}, latent first-birth time, literal source B_t,
and M_a=0. It evolves under the same original even row

    A_q=v.grad_x+L_q,
    L_q phi(v)=(1/2) int q(t,x,v,w) delta_w^2 phi(v) nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,  0<sigma<2,
    lambda_0<=q<=Lambda_0.

Work first at one native classical stage. Choose a FIXED structural
0<kappa<=lambda_0/2. Let L_r be an independent symmetric isotropic
stable process with generator kappa L_0, where L_0 has coefficient one
in the above convention. Let (S_tau^x,S_tau^v) have the joint law

    S_tau^x=int_0^tau r dL_r,      S_tau^v=L_tau.            (MSO1)

Equivalently, if psi(xi)=int(1-cos(xi.w))nu(dw), its characteristic
function is

    E exp[i(xi.S_tau^x+eta.S_tau^v)]
       =exp[-kappa int_0^tau psi(r xi+eta)dr].             (MSO2)

The joint law in MSO1 equals the actual constant-kappa kinetic future
noise (int_0^tau (tau-r)dL_r,L_tau): reverse the deterministic time
variable in its characteristic exponent. This is an equality of
one-time joint laws, which is exactly what the observation uses.

At t=T-tau put

    W=V_t+S_tau^v,
    F=X_t+tau V_t+S_tau^x+epsilon Z,
    D=W-Y,                                                 (MSO3)

where Y~rho and Z~N(0,Id) are independent of everything else.
rho is the same positive smooth JBP mask, with bounded relative
derivatives. epsilon>0 is FIXED along each characteristic, chosen
only after a finite logarithmic range is specified.

Use the native STUDENT ground and the former output weight,

    g_S(w)=<w>^(-d-sigma),       h(f)=exp(-<f>^beta),
    0<beta<1,
    E_N Psi = E_(M_t,reference,Y,Z)[g_S(W)h(F)Psi(F,D,I)].   (MSO4)

A fixed source-normalizing constant may be inserted throughout.
Only O=(F,D), T and tau are observed. The actual current phase,
reference increments, Y, Z, and the original birth time are not
newly revealed. N is a finite observation measure, not a new
conservative physical law. The original M_t is unchanged.

The terminal weight g_S(W), rather than g_S(V_t), is essential for
the exact cancellation below.

## 2. Exact cancellation at the density level

For output o=(f,d), let

    K_tau(o;x,v)=E_reference[
        g_S(v+S_tau^v) rho(v+S_tau^v-d)
        phi_epsilon(f-x-tau v-S_tau^x)].                  (MSO5)

This is the actual constant-kappa kinetic backward semigroup applied
to the terminal test

    (x',v') -> g_S(v')rho(v'-d)phi_epsilon(f-x').

Consequently

    (partial_tau-v.grad_x)K_tau=kappa L_0^v K_tau.          (MSO6)

This may also be checked first with finite symmetric jump cutoffs,
then by the paired small-jump Taylor bound. It retains the complete
reference and original tails. The Fourier exponent MSO2 supplies
the same derivative: the new noise increment is in the diagonal
direction A_tau w=(tau w,w), while the center contributes exactly
v.grad_x.

Write p_i=h(f) int K_tau M_{T-tau,i}. The actual population equation
and MSO6 give the exact reverse density identity

    p_i'=-h(f) int L_(q-kappa)^v K_tau M_{T-tau,i}
                              -p_i^birth.                (MSO7)

No separate derivative of g_S, h, or a fitted predictor is missing.
Both endpoint weights are already inside the reference terminal test.
In particular, the infinite small outgoing rates are never subtracted
as separately integrated numbers. L_(q-kappa) is the single paired
generator resulting from the difference of the two complete actions.

At fixed epsilon>0 this is an L1(output) identity. To see this without
a heat-kernel regularity theorem, average the terminal derivatives
under the reference process. First and second parent-v derivatives
act on g_S(v+S_tau^v), rho(v+S_tau^v-d), and the Gaussian through
tau v. The relative g_S and rho bounds, tau<=H, and the Gaussian
L1 derivative bounds give

    int |delta_w^2 K_tau(o;x,v)| do <=C_epsilon |w|^2
                                      (|w|<=1),
    int |K_tau(o;x,v+w)-K_tau(o;x,v)|do <=2               (|w|>1).

Uniform bounded population/source mass then gives the same L1
absolute-continuity argument as PRC-L. The stable reference law is
only averaged; no derivative of its density is required.

## 3. Unrestricted risk current and what was spent

Let u=p_1/(p_0+p_1), R=int p u(1-u), and let S be the literal
birth loss of this SAME posterior. The PRC-L concavity chain rule
applied to MSO7 yields

    R'=J_res-S,       R(T,T-a)=0,                           (MSO8)

where the COMPLETE residual current has the actual representation

    J_res=E_(M_t,reference,Y,Z)
           [-L_(q-kappa)^v {G(v)[I-u(O(v))]^2}],
    G(v)=g_S(v+S_tau^v)h(x+tau v+S_tau^x+epsilon Z),
    O(v)=(x+tau v+S_tau^x+epsilon Z,v+S_tau^v-Y).            (MSO9)

The row is evaluated at the ORIGINAL hidden physical parent (t,x,v).
An original physical velocity change w translates O by A_tau w and
W by w. It does not alter the frozen reference increments. All true
large receiving losses of MSO9 remain included.

Relative first and second derivatives of G, and its small receiving
ratios, have the same structural bounds used in PRC. With
q_res=q-kappa, which retains lambda_0/2<=q_res<=Lambda_0,
the same calculation therefore gives

    J_res<=C R-(1/2)D_res,sm-R_res,lg+S_res,cov,            (MSO10)

where the square and full receiving loss use q_res G(v+w)/G(v),
and

    S_res,cov=int p(dO) int_(0<|w|<=1)
          Cov_N(I,q_res(t,x,v,w)|O) delta_(A_tau w)^2 u(O) nu(dw).

Subtracting a constant does NOT change this coefficient covariance:

    Cov_N(I,q_res|O)=Cov_N(I,q|O).                          (MSO11)

The posterior and observation law have changed, so MSO11 does not
identify this integral with the old PRC integral numerically.
It identifies the algebraic remaining dependence on the hidden row.

The matched artificial noise has spent exactly the common-kappa
physical channel. There is no extra positive Gaussian Fisher term
of the VGF type, but neither is the spent common-channel dissipation
still available on the right side of MSO10.

For completeness, positive-floor posterior legality survives unchanged.
Normalize the finite latent measure g_S(W)M_t times the reference law.
Z and Y remain independent with their stated laws under that measure,
because g_S(W) depends on neither one. Conditional Gaussian and rho
scores give PRC-L's global output Lp derivative bounds C_epsilon.
Its observation-noise translation comparison then proves canonical
small-PV convergence. For large marks use only boundedness of the
complete original receiving test and finite original large intensity.

## 4. Reference endpoint weight is dominated by the native Student weight

The elementary full-tail estimate for the Student ground is

    |L_0 g_S(v)|<=C g_S(v).                                (MSO12)

For small marks, pair w and -w and use bounded relative derivatives.
For large marks, the same split as NLA12 gives
int_(|w|>1) g_S(v+w)nu(dw)<=C g_S(v): split the receiving region
|v+w|<=|v|/2 from its complement. On the first region |w| is
comparable to |v| and integrability of g_S pays the receiver; on
the complement g_S(v+w)<=C g_S(v). Bounded v is immediate.

Apply the elementary exponential super/submartingale estimate to
g_S(v+L_r), with its complete stable generator. For 0<=tau<=H,

    e^(-C kappa tau)g_S(v)
       <=E g_S(v+S_tau^v)
       <=e^(C kappa tau)g_S(v).                            (MSO13)

Thus the new current-phase weight, after integrating the independent
reference future, is dominated by a structural multiple of the exact
old Student endpoint weight. Native ordinary same-decoder fidelity
therefore transfers, including its original source normalization and
true exit convention. This is a nonnegative-observable comparison,
not an identification of conditional posteriors.

## 5. Full native fine face

Choose 0<p<min(1,sigma), tau<=1, epsilon<=tau. The reference spatial
noise has moment

    E|S_tau^x|^p=C_(d,sigma,p) kappa^(p/sigma)
                                    tau^(p(1+1/sigma)).     (MSO14)

Indeed its characteristic function follows from MSO2 with eta=0,
giving the stable scale [kappa tau^(1+sigma)/(1+sigma)]^(1/sigma).
The p moment is finite for p<sigma; the usual elementary large-jump
plus compensated-small-jump tail estimate also proves this directly.

By p<=1, g_S<=1, MSO13, and sup_v |v|^p g_S(v)<infinity,

    E_(reference,Z)[g_S(v+S_tau^v)
                  |tau v+S_tau^x+epsilon Z|^p]
       <=C(tau^p+tau^(p(1+1/sigma))+epsilon^p)
       <=C tau^p.                                         (MSO15)

No unweighted original velocity moment is required. The constant is
uniform in the original current parent v. After averaging M_t, this
is the same displacement input needed by the ORIGINAL spatial decoder.

More explicitly, use STB6--8/LFB's SAME deterministic separated-level
classifier J_z(t,F), with tau=e^(-z) and known t=T-tau. Its failure is
bounded by the sum of

    1_{|theta_alpha(t,X)-I|>b_0 alpha z}
    and 1_{|F-X|>(1/4)e^(-gamma z)},   0<gamma<1.

For the first term, drop h<=1 and apply MSO13. Integrate T, change
variables t=T-e^(-z), enlarge to the fixed physical strip, and then
apply layer cake in z to the original Student-weighted fidelity. Its
cost is C d_j/alpha, with native classical errors removed at fixed
alpha exactly as before. For the second term, MSO15 and Markov give
an integrable bound C e^(-(1-gamma)p z). A fixed Gaussian floor with
epsilon<=e^(-M) contributes at most

    C epsilon^p int_(z0)^M e^(gamma p z)dz <= C.

Thus the NEW unrestricted risk has the full constant fine budget

    int_(z0)^M int_(T_-)^(T_+) R(T,e^(-z))dT dz
        <= C_fine+o_j(1),   M<=c_f/alpha,
                            0<epsilon<=e^(-M).             (MSO16)

It is bounded by the loss of a specific original spatial decoder,
which ignores D. No synthetic-future decoder or posterior modulus
has been substituted. The constants are structural for fixed kappa.

## 6. Literal source face

At an actual original product birth, the phase/color measure is
m_{s,i}(dx)r_0(v)dv. Conditional on the reference noise and Z, changing
variables v=(f-x-S_tau^x-epsilon Z)/tau gives its source kernel

    K_src(x;f,d)=h(f) tau^(-d) E[
          r_0((f-x-S_tau^x-epsilon Z)/tau)
          g_S((f-x-S_tau^x-epsilon Z)/tau+S_tau^v)
          rho((f-x-S_tau^x-epsilon Z)/tau+S_tau^v-d)].        (MSO17)

On the actual source strip, tau lies in a fixed compact interval
[tau_*,H] with tau_*>0. The reference pair is uniformly tight there,
by its p moments, so a fixed compact noise event has uniformly positive
probability. Intersect it with |Z|<=1. For compact x,f,d and epsilon<=1,
every argument of r_0,g_S,rho in MSO17 is then in one fixed compact
set. Positivity and continuity give a uniform positive source-kernel
lower bound on that output compact set.

The SAME retained compact two-color birth-mass hypothesis used in
JBP15 therefore gives its identical predictor-uniform source conclusion,

    int_(T_-)^(T_+) int_(T-b)^(T-a) S(T,tau) d tau dT
        >=c_source>0,                                     (MSO18)

uniformly in epsilon<=1 and in the native model after its specified
source errors are removed. This uses the actual birth strip and actual
same-posterior source loss. It is not a lower bound for arbitrary
continued endpoint laws. No regularity or lower bound for the joint
kinetic stable density was required: the genuine product velocity
receiver supplies the change of variables in MSO17.

## 7. Exact remaining obligation

MSO8, MSO10, MSO16 and MSO18 yield the same conditional contradiction
as PRC-C if the following NEW-posterior estimate is established:
the signed covariance in MSO10 must be paid on every required weighted
prefix by its retained half-small square, complete large receiving loss,
a STRUCTURAL bounded risk clock, and native-vanishing errors at each
fixed epsilon and finite log range.

That estimate is not proved here. The conditional covariance does not
vanish merely because the reference noise matches a common subchannel.
Local selected-field work does not control q-kappa automatically; the
original selector tests remain relevant. A coarse bound proportional
to R/tau, if separately justified, would still be a critical clock and
would not by itself contradict MSO16.

If one instead freezes the endpoint weight at g_S(V_t), MSO6 no longer
holds for that weighted kernel: reference subtraction leaves the exact
ground commutator. The coevolving terminal weight in MSO4 is what removes
it. Returning to a fixed physical weight after the current calculation
would reintroduce the omitted term.

This is a new exact observation family and native reduction, not a
solution of the target and not a proof of the missing covariance sign.

Exact inherited sources consulted:

- JBP v1, 8435117a14ed78899841d99957ccb64c3d01d5e1:
  unchanged original population, source geometry, and classifier interface.
- PRC-L v2, 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049:
  L1 unrestricted-risk chain rule and fixed-floor score legality.
- PRC v1, bcc24c5be9d723a0ef1df376fb913221e30739fc:
  exact conditional row covariance and complete retained forms.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  Student ground, bounded complete potential, and same-decoder fidelity.
- STB v2, 8a30f8d9d82ae97508e65ba65730ba696582dc91:
  sharp same-decoder level sets and horizon-to-time layer cake.
- PRC-C v1, d9abebd4ad91abb312fcdf3819f3826178b905ae:
  required uniform prefix and native limit order.

The argument imports no variable-coefficient heat-kernel estimate.
