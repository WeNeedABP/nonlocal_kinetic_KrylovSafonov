# Spatial bit fidelity limits the old-bit velocity witness

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **BFL**, version 1.
Status: elementary exact consequence of OBV's bounded witness;
independent audit requested. No claim about the unmarked FVC median
witness or the native target is made.

Fix any actual positive weighted population of (t,X,V,I), with
I in {0,1}. All conditionals below use THIS SAME weighted measure.
Normalize each nonzero (t,x) fiber. For R>0 put

    a_R=P(|V|<=R | t,x),
    pi_i^R=P(I=i | t,x, |V|<=R),
    m_i^R=E[V | t,x, |V|<=R, I=i].

Use zero for the witness when a_R=0 or a color is absent. OBV's
bounded, centered old-bit witness has covariance vector

    C_R=a_R min(pi_0^R,pi_1^R)(m_1^R-m_0^R).       (BFL1)

For EVERY common spatial decoder theta(t,x) in [0,1],

    |C_R| <= 2R E[1_(|V|<=R)|I-theta(t,X)| | t,x]. (BFL2)

Indeed, |m_1^R-m_0^R|<=2R. Also

    pi_0^R theta + pi_1^R(1-theta)
                                      >=min(pi_0^R,pi_1^R).

Multiply these two bounds by a_R. This proves BFL2, including all
zero-color cases, without a velocity moment assumption. It applies
unchanged after any positive population weighting, PROVIDED the
conditional centering and the fidelity on the right use that same
weighted population.

If its (t,x) marginal is m, integration gives

    integral |C_R| dm
              <=2R integral 1_(|V|<=R)|I-theta(t,X)| dN. (BFL3)

In particular, on a measure for which the actual native spatial
fidelity is at most C d_j, this covariance witness has integrated
size at most 2RC d_j for every fixed R. It therefore cannot at the
same time supply a structural positive lower bound on a set whose
weighted mass stays positive. This is a conditional implication:
no fidelity estimate is transferred here to an uncontrolled weight.

The limitation concerns the SPECIFIC old-bit witness BFL1. It does
not bound the optimized, unmarked median-velocity witness from FVC,
and it does not imply that the conditional velocity law has small
dispersion. A nearly deterministic bit given X can coexist with a
widely dispersed velocity given X. RFD gives a separate positive
example of exact fiber dispersion in the inherited singular-carrier
law; it supplies no synchronized native near-bit field.

Consequently the potential remaining FVC route must establish a
paid common-spatial-field derivative trace for a suitable velocity
witness, as OBV/FST state. The immutable old bit alone does not
provide a uniform lower bound through BFL1 on the same region where
the required spatial fidelity is already small.

Exact dependency: OBV
`7eb7c0076c86f11f6b91a934af295938340e5815`, formula OBV3.
The proof above uses only its displayed bounded-velocity covariance
formula and elementary binary loss algebra.
