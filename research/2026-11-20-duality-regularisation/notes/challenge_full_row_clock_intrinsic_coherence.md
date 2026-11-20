# Full-row clock transport ties the scalar variance to residual intrinsic covariance

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **FRC34**.
Status: exact frozen FULL-row identity and a logarithmic-scale resolvent
bound. Independent audit requested. It does not yet transfer the row
bound into the actual posterior-weighted operational source.

## 1. The native representation, not arbitrary Gaussian labels

The complete GTC source was recovered and read:
`research/2026-10-30-second-window/root_all_dimensional_gaussian_tilt_clock.md`,
exact **86fa7af3b306a4043b5df81885b1d35ffba045de**.
Fix ONE genuine frozen full row k(w)=k(-w) satisfying

    0<lambda<=k(w)<=Lambda,
    a=sigma/2 in (0,1).

For actual Gaussian variance theta>0 define

    m(theta)=int k(w) gamma_(theta I)(w)dw,
    B(theta)=a theta^a int_theta^infinity
                                      m(r)r^(-1-a)dr.       (FRC1)

Both m and B lie in [lambda,Lambda]. The exogenous mark Q and its
transported variance theta=theta_k(Q) satisfy GTC's exact tail equation,
so

    B(theta)=(theta/Q)^a.                            (FRC2)

The common stable normalization cancels in FRC1--2. At this Q the
actual original endpoint row is

    P_(k,Q)(dw)=k(w)gamma_(theta I)(w)dw/m(theta).    (FRC3)

Fix a positive common branch weight c for which the half-floor
extraction is valid, and set c_-=lambda^(1/a). Thus

    P_(k,Q)=c G_Q+(1-c)R_(k,Q),
    G_Q=N(0,c_-Q I).                                (FRC4)

For example the structural c in AGR34 is valid. The residual row is
a bounded positive even tilt relative to the SAME gamma_theta.
Let J_(R,0)(Q) be the initial Jacobian of its normalized PMG bridge.
Because that row is even, this is its normalized endpoint covariance:

    J_(R,0)(Q)=theta^(-1) Cov_(R_(k,Q))(w).           (FRC5)

All derivatives below vary theta while keeping the ENTIRE row k fixed.
No physical derivative of a measurable state coefficient is taken.

## 2. Exact relation between the covariance and clock-scale derivative

Gaussian differentiation gives

    2theta m'(theta)/m(theta)
       =tr[J_(orig,0)(theta)-I].                    (FRC6)

The removed Gaussian has covariance c_-Q I. Consequently

    (1-c)[J_(R,0)(Q)-I]
       =J_(orig,0)(theta)-I
                        +c[1-c_-Q/theta]I.         (FRC7)

Thus the original transported scalar label and residual intrinsic
covariance cannot be chosen independently while retaining a common
native full row over every mark size.

To expose the relation, put

    u=log theta,
    f(u)=log[m(e^u)/lambda],
    g(u)=log[B(e^u)/lambda],
    j(u)=(1-c)tr[J_(R,0)(Q(e^u))-I].                (FRC8)

Here 0<=f,g<=Gmax=log(Lambda/lambda). Direct differentiation of FRC1
and then FRC7 yield

    g'=a(1-m/B),
    f=g+log(1-g'/a),
    j=2f'+cd[1-exp(-g/a)].                          (FRC9)

In particular a-g'=a m/B stays in
[a lambda/Lambda,a Lambda/lambda]. Eliminating f proves the EXACT
one-dimensional logarithmic-scale equation

    -[2/(a-g')]g''+2g'+cd[1-exp(-g/a)]=j.           (FRC10)

The Gaussian average m is smooth for theta>0 even for measurable k;
the tail relation then makes all these identities classical on every
compact logarithmic-scale interval.

## 3. A positive resolvent bound on the complete scale line

Set

    A(u)=2/(a-g'(u)),
    A_min=2lambda/(a Lambda),
    A_max=2Lambda/(a lambda),
    mu=(cd/a)(lambda/Lambda)^(1/a)>0.                (FRC11)

Since 0<=g<=Gmax, the elementary bound
1-exp(-g/a)>=exp(-Gmax/a)g/a gives

    -A(u)g''+2g'+mu g<=j(u).                        (FRC12)

Choose a fixed kappa>0 satisfying

    A_max kappa^2+2kappa<=mu/2.

For instance any positive
kappa<=min(mu/8,sqrt(mu/(4A_max))) works. Define

    v(u)=[1/(2A_min kappa)]
                int_R exp(-kappa|u-z|) j_+(z)dz.    (FRC13)

The function j is uniformly bounded by the residual tilt covariance
bounds, so this integral is finite and bounded. Distributional
differentiation, followed by the ordinary continuous version, gives

    v''=kappa^2 v-j_+/A_min,
    |v'|<=kappa v.

Hence

    -A(u)v''+2v'+mu v
       >=[mu-A_max kappa^2-2kappa]v+j_+
       >=j_+.                                      (FRC14)

The bounded-function maximum principle on the full real line, with
positive zeroth-order coefficient mu, implies g<=v. One direct proof
applies the interior maximum test to
g-v-epsilon sqrt(1+u^2), then sends epsilon to zero; all derivative
errors are O(epsilon) because A is bounded. Thus

    g(u)<=C int_R exp(-kappa|u-z|)j_+(z)dz.          (FRC15)

This is a genuine full-row coercivity statement. In particular,
J_(R,0)=I at every scale forces g=0, hence B=m=lambda and
theta_k(Q)=c_-Q. A nontrivial constant scalar clock factor cannot be
hidden in a completely trivial residual PMG tilt at every scale.

Squaring FRC15 by Cauchy--Schwarz and using the bounded exponential
map from g to theta/Q gives

    |theta_k(Q)/Q-c_-|^2
       <=C int_0^infinity
            exp[-kappa'|log(Q'/Q)|]
            ||J_(R,0)(Q')-I||_F^2 dQ'/Q',          (FRC16)

where kappa'=kappa lambda/Lambda>0 is admissible. Indeed
dlog Q/du=m/B lies in [lambda/Lambda,Lambda/lambda], so the logarithmic
change of variables has both structural Jacobian bounds and
|u'-u|>=(lambda/Lambda)|log(Q'/Q)|. Every Q' in FRC16 refers to the
SAME frozen full row k, not a different incoming history.

## 4. Why this is not yet the missing operational payment

For a fixed positive Gaussian observer the exact centered signed
matrix remainder splits as

    R_matrix=-(1/8)int e(A_1-A_0):(V_1-V_0),
    A_i=E_i[theta]I+E_i[theta(J^2-I)].               (FRC17)

Here V_i are the centered posterior Gaussian-score covariances, and
E_i are the ACTUAL output posteriors. WIP/IGS supply a weighted
square reserve for J-I and its derivatives. They do not, by their
algebra alone, pay the scalar term

    -(1/8)int e(E_1 theta-E_0 theta)tr(V_1-V_0).     (FRC18)

FRC16 identifies a possible native route to that baseline: its
frozen scalar label is bounded by residual initial intrinsic
covariance across the full mark-size family. But two further
operations are NOT proved here:

1. Passing from the initial J_(R,0)(Q') row tag to the actual
   posterior-weighted interior intrinsic source at that Q', with
   the original receiving-height feature and output test retained.
2. Transferring the cross-Q logarithmic convolution through the
   actual Palm/source law and singular mirror weights.

The second is substantive even for scalar numerical weights.
kappa' need not exceed the stable index a. Therefore convolution
with exp(-kappa'|log(Q'/Q)|) need not be bounded on the unweighted
stable measure Q^(-1-a)dQ. It would be incorrect to replace FRC16
by an all-scale nu_a bound with no additional weight calculation.
Likewise a small raw tail after a fixed logarithmic scale cutoff
is not freely integrable against a critical history clock.

The new result is the exact native coherence equation FRC10 and
its structural resolvent estimate FRC16. It removes the freedom to
treat transported variance and residual tilt as independent generic
labels. It does not yet close the signed matrix estimate, change an
actual physical law, or resolve the unrestricted Holder target.
