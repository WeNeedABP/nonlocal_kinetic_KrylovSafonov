# Root audit of the heat-aware signed entropy envelope

Date: 3 November 2026. Reviewer: /root.
Source: defect_entropy_heat_aware_signed_envelope.md,
78fd64604e45ec71d1892d54df85e05e0c450f39.
Verdict: NO_GAP_FOUND in HSE1--6. The actual normalized-law integral is
still unpaid; the frozen-response envelope is not a target theorem.

I reconstructed the calculation directly from the audited LER identity.
At a paired mark m=phi'_I(u)delta_w^2u/2, e>=0 is its paired Bregman
heat, and h=m+e=delta_w^2 phi_I(u)/2. The exact density of S_I-H_I is
therefore a E m-E(kh), with no missing factor of two. All receivers
retain the SOURCE'S immutable label. The selected a minimizes a E m.

For P=E m_+, N=E m_-, C=E e and Q=E min(e,m_-), pointwise addition
of e to m gives E h_-=N-Q and E h_+=P+C-Q. Also
E(kh)=lambda E h_+-Lambda E h_-+C_row, where
C_row=E[(k-lambda)h_++(Lambda-k)h_-]>=0. Substitution separately on
P>=N and P<=N yields exactly

    R=(Lambda-lambda)min(P,N)-lambda C
                     -(Lambda-lambda)Q-C_row.

At P=N the selected a has no effect. This proves the claimed identity,
not just an upper bound. The alternate pointwise verification in HSE6
has the same signs on m>=0, m<0<=h, and h<0.

For frozen (m,e), the minimizing original k is lambda on h>0 and
Lambda on h<0. These sets are even in the mark, so this extremizer
belongs to the allowed frozen row box. The resulting upper envelope is
min{D E h_--lambda C, D E h_+-Lambda C}. It is an upper bound for the
ACTUAL signed excess R. The note correctly does not identify it as an
upper bound for LER's already relaxed J_I-H_I with actual k in its heat.

When E m<=0, the second branch has a positive integrand only for m>0,
where it is Lambda m+lambda log(1-m)-lambda ell(r)/2. The unique nonzero
root follows from the strict increase of -log(1-m)/m on (0,1). When
E m>=0, the first branch can be positive only for m=-x<0 and h<0;
its value is -lambda x+Lambda log(1+x)-Lambda ell(r)/2. The displayed
asymmetry condition already implies h<0, and the logarithmic ratio has
the claimed unique positive root. Differentiating these two scalar
expressions gives both finite maximum values in HSE14.

The finite heights are not integrated against an infinite bare mark
mass. Integrability instead follows from the centered-response and heat
bounds of BOR/LER, with Q<=C, Q<=N and |h|<=|m|+e. Thus the full-horizon
identity and its initial-overlap lower bound retain the correct cutoff
and terminal limits for every fixed alpha,delta.

Finally the fixed-test label-separation identity is the elementary
formula min(P,N)=(P+N-|P-N|)/2. The two newly selected continuations
would change, so the note properly declines to infer monotonicity of
their numerical excesses. The small symmetric-cosine calibration still
has linear opposing curvature and quadratic heat, and so does not pay
the remaining region pointwise. Its missing sharp opposite anchors
are explicitly retained.
