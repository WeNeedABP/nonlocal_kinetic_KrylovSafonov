# Compare all exponential testing capacities on one drift-preserving law

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **ETC32**, version 1.
Status: exact comparison and a polynomial unweighted-capacity corollary;
independent review requested. No observer endpoint payment is asserted.

## 1. One actual law and nonnegative original receiving fields

Use the complete ZDH32 source and its exact independent review,
`native_zero_birth_drift_preserving_exponential_history.md`,
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, and
`receiving_audit_zero_birth_drift_preserving_history.md`,
`f0bdedf6d0fd5249df991880470d19b92fd414cc`.

Fix ONE already constructed ODP/ZDH law, its actual row q and honest
source stop. Put h_i=F_i/alpha>=0 globally, including all original
velocity receivers. For any testing theta>0 define

    g_(i,theta)=exp(-theta h_i),
    G_theta(t)=int mu_t(dz) sum_i int q(t,z,w)
       g_(i,theta)(t,z)
          Phi(g_(i,theta)(t,z+D0w)/g_(i,theta)(t,z)) nu(dw).

The source law is not changed when theta is changed. Its posterior
feedback gain, if any, remains tied to the feature functional for which
that law was constructed; no new gain is inferred for a different test.

## 2. Exact full-mark comparison

For nonnegative a,b and theta>=theta0>0, set

    Q_theta(a,b)=exp(-theta a)
                       Phi(exp(-theta(b-a))).

Taylor's formula for exp(-theta x) gives

    Q_theta(a,b)=theta^2(b-a)^2 int_0^1(1-s)
                           exp[-theta((1-s)a+s b)] ds.

The interpolated height is nonnegative, so pointwise

    0<=Q_theta(a,b)<=(theta/theta0)^2 Q_theta0(a,b).    (ETC1)

This holds for both increasing and decreasing receiving heights. It
does not replace a receiving value by a tag or discard an opposite
feature. Integrating against the SAME nonnegative actual q, source
population and full stable measure yields

    G_theta(t)<=(theta/theta0)^2 G_theta0(t).           (ETC2)

The same inequality holds after ordinary-time integration up to the
honest source stop. It is valid even for nonnegative extended integrals;
ZDH's finite capacity then proves finiteness at every fixed theta.

## 3. Polynomial dependence on a large fixed testing parameter

Let A be ZDH's structural normalized height source constant on a fixed
strip of length T. Its corrected integrating-factor estimate implies,
after the classical j limit at fixed alpha,

    integral G_theta0 dt
       <=exp(A theta0 T)-1
                      +exp(A theta0 T-theta0 s_alpha/alpha),   (ETC3)

with the same zero-birth and residual qualifications as ZDH9. Finite
stages retain those original birth/source errors. Combining ETC2--3
gives, for ANY fixed 0<theta0<=theta,

    limsup_j integral G_theta dt
      <=(theta/theta0)^2
          [exp(A theta0 T)-1
                    +exp(A theta0 T-theta0 s_alpha/alpha)].    (ETC4)

If A>0, set x=A theta T. For x<=1 use theta0=theta. For x>1 use
theta0=1/(A T). Since s_alpha tends to a positive constant, the
subsequent native alpha limit gives

    limsup_(alpha down to0) limsup_j integral G_theta dt
       <=(e-1) x max(1,x).                              (ETC5)

Thus large FIXED testing parameters admit an O((A theta T)^2)
unweighted capacity bound on this same law, instead of using the
larger direct estimate exp(A theta T)-1. If A=0, the native limit of
this capacity is zero for every fixed theta, directly from ETC3.
No uniform theorem for an alpha-dependent unbounded theta is asserted.

## 4. What this comparison does not pay

ETC5 controls the unweighted ordinary-time integral. The causal current
may contain additional physical or age integrating factors; ETC5 does
not remove them. In particular BCT32's superlogarithmic tradeoff and
its worst-age-weight obstruction are not repaired by this comparison.
Source-age correlation or another genuine same-history term is still
needed. This note strengthens a testing resource on an already valid
law; it does not transfer the resource to the FCF/SHF forecast laws.
