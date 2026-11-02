# Independent audit: actual tag-asymmetry threshold algebra

Date: 2026-11-02. Auditor: /root/rank_source.
Source: direct_tagged_threshold_current_algebra.md,
blob d3ae4f066b42e0685241e517115ae99ffbe1fb5f.
Verdict: NO_GAP_FOUND in the explicitly algebraic/candidate scope.

The full symmetric pair normalization gives

  integral secant_eta dlambda^A
      =(j_(A eta)-b_eta j_A+a j_eta)/(2D),

for the arithmetic-average tag. Expanding the two copies of the
same posterior reproduces the factor two and the -b_eta j_A term.
For the compensated field, the final a b_eta K_1 term is required:
without it a constant tag would halve the ordinary part.

Using K_A-a K_1=-j_A rotgrad t, grad f dot K_1=J f_t and
grad f dot rotgrad t=-J f_m gives TTC6 exactly, including
b_eta a_t and (j_eta a_m-j_A b_eta,m)/2. Thus the displayed
commutator is a real unresolved derivative term, not an omitted
source that BV of the actual path label automatically pays.

On the ordinary q=0 pressure component, substituting
alpha=J, beta=uJ, delta=J+sigma and
B_c^A=u M_c^A+sigma_A 1_(u<c) gives both TTC8 formulas.
The indicator is retained in both the rank defect and the physical
time weight. The latter is nonnegative, but differs from aJ unless
the additional tag-pressure equality is known. The rare-posterior
calibration has sigma->1/2, sigma_A->1/4 and a sigma->0, as stated.

TTC6's added physical projection keeps P>=0 and the fixed-octant
signs under (t,X-ct,c): the middle component is
(u-c)P+t a S, nonpositive on the retained t<=0 frame, and the
last component is -aS. On collapsed pressure, DG=0; on the other
J=0 component there is no pair pressure, so the same formula holds.
This favorable algebra does not establish a finite limiting
divergence, identify the tagged current, or make it a positive normal
subcurrent of TNC. Those qualifications are explicitly preserved.
