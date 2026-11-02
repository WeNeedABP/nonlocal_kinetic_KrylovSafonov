# Independent audit of the actual history-label weighted clock

Date: 2026-11-02. Auditor: /root/signed_current.
Frozen source: `root_history_label_weighted_stochastic_identity.md`,
blob `d0b1baba2ec7434f0e04240ff3e2ea888d85919f`.
Verdict: NO_GAP_FOUND in HLS1--6 in their displayed moment and actual
semimartingale-label scope. The supporting AES hash is
`bd8d836d137b6a4711e26ef4ac6fa45b6b5ee3b8`; the shortened value in
the frozen note's final source list is an editorial typo only.

The label extension was checked separately from the compact velocity
entropy case. For any one of T,VT,b_T,b_VT, Cauchy--Schwarz bounds its
signed cumulative mass on an interval by its uniform L2 norm times
the square root of the old spatial concentration modulus. Thus all
four partner-position convolutions converge uniformly in x and
uniformly in time, with essential uniformity sufficient for the drift
terms. No continuity of the row or drift in time is required.
Joint stochastic continuity and uniform L2 integrability give the
continuity of the cumulative values. Their evaluations along the
first path and the integrated cumulative drifts are consequently
continuous, adapted and deterministically bounded.

The true product formula for T'F_e(x-X') uses b_T, and the formula
for V'T' uses its entire drift b_VT. Position is continuous FV, so
there is no extra jump correction with the CDF. The flux V'^2T' is
integrable from the displayed VT and V square moments. Subtracting
these exact cumulative drifts gives the two finite-observation
derivatives in HLS3 and then the positive tube

       E' integral (V-V')^2 T' g_e(X-X')dt.

The bounded-bracket maximal inequality passes the stochastic integral
in supremum L2 because the primitive errors are deterministically
uniform. Endpoint products use the first path's H2 bound. The
limiting combination is continuous and increasing, without asserting
BV of either individual primitive.

For the crossing identification, the label is continuous at meetings
under the stated hypothesis. A fixed nonzero-speed change of variables
therefore retains its actual meeting value. To remove an unbounded
label, truncating sup T' only in this identification estimate is
legitimate; no semimartingale equation is claimed for that nonadapted
truncation. The bound sup T' times the unlabeled tube, WCP's uniform
sixth moment, and arbitrarily high label moments give a uniform Lp
bound for every p<6 and a vanishing label tail. The same estimate
controls the limiting meeting sum. The dense-time identification is
then indistinguishable before any genuine source interval is selected.

The two applications use the following drifts. Under BCR's Q law the
A rate is 2lambda and its reset has jump (1/h-T_pre)/2, giving
b_T=lambda/h-(1/h+lambda)T. For ASP the jump is 1/h at rate lambda,
giving b_T=(lambda-T)/h. In both cases the same jump's velocity mark
is even and the label increment is mark-independent, so its predictable
covariance with V is zero. Therefore b_VT=Vb_T as stated. Other
physical jumps leave the label unchanged. BCR's cap or ASP's actual
Poisson count moments, together with H6 velocity moments, verify the
four required L2 bounds for each fixed h. No uniform-in-h estimate
is silently obtained from this verification.

The result is a positive tag-weighted pressure clock. Its symmetric
version weights by (T+T')/2. The signed base transport flux instead
uses (T-T')/(V-V'). Neither taking the symmetric clock nor the
running-maximum stochastic estimate divides by that gap. HLS6 keeps
this distinction and does not promote the result to the missing
nonlinear base entropy bound.

The author subsequently corrected only the supporting AES hash in
HLS. The revised HLS blob is
`80427cca7c72992bf9a4c53b0cf7472b46b5ef75`; its proof is unchanged,
so the same audit verdict applies.

Correction recorded at 2026-11-02 15:34 UTC: the first version of this
audit repeated HLS9's missing factor 1/h in the constant part of the
BCR drift. Direct independently detected it. Multiplying the rate
2lambda by the reset increment (1/h-T_pre)/2 and adding -T/h gives
lambda/h-(1/h+lambda)T, as displayed above. BCR's original formula
a_h*kappa_h already has the correct value lambda/h. The abstract
HLS1--6 identities, the aligned relation b_VT=V*b_T, and the fixed-h
moment verification are unchanged. The application line in the frozen
HLS source and the earlier version of this audit must be read with
this correction; the original assertion that both explicit application
drifts were correct was an audit error.
