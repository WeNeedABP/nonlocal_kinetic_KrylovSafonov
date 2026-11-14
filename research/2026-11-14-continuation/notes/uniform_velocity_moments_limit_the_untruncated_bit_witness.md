# Uniform velocity moments limit the untruncated old-bit witness

Date: 2026-11-14 UTC. Author: /root. Abbreviation: **BFM**, version 1.
Status: elementary positive extension of BFL under an explicit moment
premise. No new native moment or spatial derivative trace is asserted.

Let N be a finite positive measure of (t,X,V,I), I binary, with spatial
marginal m. All conditional quantities use this SAME measure. Let
theta(t,x) be any spatial [0,1]-valued decoder and put

    epsilon=int |I-theta| dN,
    e(t,x)=E[|I-theta| | t,x].

Assume the first velocity moment exists. Define the untruncated old-bit
covariance vector C_I as in OBV1, zero when a color is absent:

    C_I=Cov(I,V | t,x)/max(pi_0,pi_1).

Since theta is constant on each fiber, subtracting it leaves covariance
unchanged. As max(pi_0,pi_1)>=1/2,

    |C_I|<=2 E[|I-theta||V| | t,x]
                         +2 e(t,x) E[|V| | t,x].         (BFM1)

For every R>0, splitting each velocity expectation at R and using
|I-theta|<=1 and e<=1 gives

    int |C_I| dm <=4R epsilon
                         +4 int_(|V|>R) |V| dN.          (BFM2)

Hence uniform integrability of the first velocity moments, together
with epsilon tending to zero, forces this integrated witness to zero.
This states a uniform family premise, not just finiteness of each
family member's first moment.

More quantitatively, if p>1 and M_p=int |V|^p dN<infinity, then

    int |C_I| dm <=4 M_p^(1/p) epsilon^(1-1/p).          (BFM3)

For the first term of BFM1, Holder gives the claimed factor because
|I-theta|^(p/(p-1))<=|I-theta|. For the second term use Holder on m,
e^(p/(p-1))<=e, and conditional Jensen:

    int (E[|V| | t,x])^p dm <=int |V|^p dN=M_p.

These arguments work for finite unnormalized N; no total-mass factor
has been omitted. Zero-fidelity and zero-moment cases follow directly.

Thus an untruncated old-bit mean witness also cannot give a structural
positive coercivity floor on a set of nonvanishing weighted mass when
the SAME spatial fidelity tends to zero and the displayed uniform
moment premise holds. BFL already gives the fixed bounded-velocity
statement without any moment assumption. Neither result bounds FVC's
optimized unmarked velocity dispersion or supplies a derivative trace.

Exact definitions: OBV `7eb7c0076c86f11f6b91a934af295938340e5815`;
BFL `d258e3a9df8caf59c19e32f5b3c97e7d40e7610a`.
The covariance and Holder argument above is self-contained. No claim
is made that an uncontrolled reweighted native population satisfies
the uniform moment premise.
