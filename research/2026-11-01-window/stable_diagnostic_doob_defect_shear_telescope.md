# A bounded Doob entropy defect has an exact shear-face telescope

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact same-prior value/current interface; independent audit
requested. Only the SHEAR AVERAGE of a current difference is paid.
Bounded values are not used to bound an unaveraged derivative.

## DST1. A covariance-uniform interval for the entropy defect

Fix finite positive latent measures mu0,nu0,muD,nuD with

    mu0<=muD<=(1+delta)mu0,
    nuD=eta nu0+beta,  0<eta<=1,  0<=beta<=K mu0.

Write M=mass(mu0), N=mass(nu0), B=mass(beta). Apply ANY common
positive observation O_A to all four measures, and denote their
regularized entropies by F0(A),FD(A). Define

    E(A)=FD(A)-eta F0(A).

The following interval is uniform in the observation:

    -eta N log((1+delta)/eta)
       <=E(A)<=K eta N+[psi(K)/K]B,                (DST1)

with psi(K)/K=0 at K=0. To prove it, convexity and a direct derivative
calculation give for r>=0

    eta psi(r)+eta r log eta<=psi(eta r)<=eta psi(r).

Increasing an old denominator from m to at most (1+delta)m decreases
entropy by at most mass(n)log(1+delta), since its derivative with
respect to log m is m[log(1+r)-r]>=-n. These prove the lower bound.

For a,b>=0, concavity of log gives

    psi(a+b)<=psi(a)+b log(1+a)+psi(b).

With b/m<=K, log(1+eta r)<=eta r and
psi(b/m)<=[psi(K)/K](b/m), this yields

    H(m,eta n+b)<=H(m,eta n)+K eta N+[psi(K)/K]B.

The old denominator increase is favorable, proving the upper bound.
Using B<=KM recovers the weaker convenient term M psi(K).

For the actual fixed-lag Doob pair, eta=exp(-ell/h),
delta<=C ell and K<=C min(ell/h,1). All these are prior measure
inequalities, so they survive actual clock labels and any common
observation without a spatial regularity assumption.

## DST2. The exact Student shear derivative and its endpoint payment

Let O_A convolve with a full-phase Student of covariance A>0, and
optionally with another fixed common convolution kernel. In particular
an additional Gaussian covariance is fixed in this derivative. Other
fixed observations or retained labels may first be absorbed into the
latent priors; an arbitrary noncommuting postprocessing of the Student
output is not included in this derivative statement.
Let J_kin=[[0,I],[0,0]], H(A)=J_kin A+A J_kin^T, and

    A_u=exp(u J_kin) A exp(u J_kin^T).

RCA's exact shear identity gives

    P_D,St(A)-eta P_0,St(A)=-D_(H(A))E(A).

Therefore for every finite a<b,

    int_a^b [P_D,St(A_u)-eta P_0,St(A_u)]du
                                  =E(A_a)-E(A_b).  (DST2)

At each positive starting covariance, all derivative integrals are
well-defined on this compact shear interval. DST1 bounds the right
side by the WIDTH of its fixed interval, not by an uncontrolled
derivative of a bounded function. Consequently

    |int_a^b [P_D,St-eta P_0,St]du|
       <=eta N log((1+delta)/eta)+K eta N
                                      +[psi(K)/K]B. (DST3)

No covariance comparability along the orbit is needed for this
DEFECT payment. The underlying two priors and any other observation
parameters are kept fixed throughout each shear integral.

## DST3. The actual fixed-lag face costs only source mass over its length

Let L be the total accepted-source mass and integrate current physical
time over an allowed fixed-lag strip. Then int N_s ds<=L. The future
Doob addition has total mass

    B_s=int_s^(s+ell) h^(-1)exp(-(s+ell-u)/h) L_u du,

after averaging actual histories and retained clocks. Fubini gives

    int B_s ds<=(1-exp(-ell/h))L=(1-eta)L.          (DST4)

Thus after physical time and clock averaging, the right side of DST3
is at most

    L[eta log((1+C ell)/eta)+K eta
                                  +(psi(K)/K)(1-eta)].       (DST5)

For ell=c h and bounded h this is C_c L. A shear interval of length
h therefore pays the absolute value of the SIGNED SHEAR-AVERAGED
current difference by C_c L/h, uniformly in its starting positive
covariance. This is stronger than using a generic old mass/time term.

If the observation has an additional Gaussian velocity component,
P_St in DST2--5 denotes ONLY the Student current. A physical-current
claim must also retain that Gaussian contribution or use its separate
GHC/SGC payment. No nonlinear current is interchanged with coarsening.

## DST4. Exact attenuation sign and the remaining chronological gap

For pure attenuation (delta=0,beta=0), the scalar defect has

    d^2/dr^2[psi(eta r)-eta psi(r)]
       =-eta(1-eta)/[(1+eta r)(1+r)]<=0.

Its perspective is concave, so every common Markov observation Q
increases that defect. Equivalently its common entropy loss satisfies

    L_Q(m,eta n)<=eta L_Q(m,n).                    (DST6)

This is a precise scaling sign, not a general monotonicity of relative
heat loss under an unrelated blur. The future beta and old-denominator
perturbations require their own heat-response payment; bounded E
alone does not bound an integral of their small-q differences.

For A=diag(S^2 I,R^2 I), a shear interval of length h produces
spatial covariance S^2 I+u^2R^2 I and cross covariance uR^2 I.
The averaged current in DST3 therefore visits spatial scales of
order hR even when S tends to zero. DST3 does not identify that
average with the physical current at A, nor does it prove entropy
retention at that coarser scale. TBT and ASR explain why the latter
is a substantive additional issue.

Finally, the same eta multiplies both the leading physical entropy
and its shear current. Dividing an averaged Doob estimate by eta
does not by itself improve the coefficient of F/h. The useful new
payment is the bounded DEFECT face (DST2), to be inserted only in a
rectangle that actually contains that same shear face. A complete
chronological rectangle with the needed fine edge is not supplied.
