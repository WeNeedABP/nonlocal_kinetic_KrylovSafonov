# Independent audit of the physical rational-noise hierarchy

Date: 2026-11-02. Auditor: `/root/direct_route`.
Source: `direct_rational_physical_moment_hierarchy.md`, blob
`df890f2120d2c75c9697708f35a32fa764c6a3c2`.
Verdict: PASS RPM1--6, with their stated finite-moment/source scopes.

Direct convolution of the true flux v_0 mu gives T f=div Z+C_0+S_0
and T Z=div W+C_1+S_1, with both signs as stated. The second-moment
equation must retain its combined flux: its absolute integral is
bounded by d R^2 integral |v_0|mu, whereas the separate third absolute
noise moment is infinite. This distinction is correctly retained.

For D=partial_t+(v-B).grad, quotient differentiation gives
D B=div A+A grad log f+(C_1+S_1-B(C_0+S_0))/f.
Integrating D(f^gamma|B|^2), using div(v-B)=-div B, gives the first
term (gamma-1) integral f^gamma|B|^2 div B. Integration by parts of
2 integral f^gamma B.div A leaves exactly -2 integral f^gamma A:grad B
and -2(gamma-1) integral f^gamma B.A grad log f. No sign was dropped.

The sharper edge follows from the literal kernel identity
|u|^2 p_R=R^2[(d+1)C_R-p_R]. Conditional Cauchy--Schwarz followed by
Holder and g=f*J_R, J_R a probability, gives V_gamma<=d R^2 H_gamma
for all gamma>=1. This is stronger than the earlier RACP constant and
requires no velocity moment on the prior. At gamma=1 both observation
densities have the same mass; the endpoint is paid directly.

For bounded physical jumps, D^2(u^l p_R) is bounded by C p_R for
l=0,1,2, and rational moderation on the fixed mark ball pays every
collision numerator. In RPM6 the apparent term linear in |B| is
integrable against f^gamma by the just-proved potential bound. A
bounded-rate compact-mark whole source gives S_0<=C f and
|S_1|<=C(f+A_1); the same Holder estimate controls A_1. This supports
RPM11. The source is explicitly distinguished from a recent cohort
whose source has the additional 1/h factor. It is not legal to erase
that factor, and the source does not do so.

Finally, in the finite-probability free compression V=-X/(t_*-t),
the observed posterior prior velocity is deterministic at fixed x.
Hence A=0, B=v+x/(t_*-t). Integrating p_R^gamma in radial variables
gives its second moment d R^2/[gamma(d+3)-d-2], confirming RPM13.
Both H_gamma and any fixed coercive combination H_gamma+cV_gamma/R^2
therefore have logarithmic growth derivative d(gamma-1)/(t_*-t).
This exactly refutes a strict cancellation from these two energies
alone. Its zero jump row is openly stated, so it is NOT a lower-active
stable-law or Holder counterexample. A successful lower-floor estimate
must use information absent from this static moment algebra.
