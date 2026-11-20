# Independent audit: the relative-Fisher carrier obstruction

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `../notes/duality_relative_fisher_carrier_obstruction.md`, frozen
blob `669138f08cfec423d9d9f3421389d2abe2863165`.

Verdict: **NO_GAP_FOUND in the stated auxiliary obstruction.** This verdict
does not assert a counterexample to the physical kinetic estimate. The
candidate correctly limits its conclusion to changing carriers in an
all-prior auxiliary estimate without additional payment.

## 1. Inputs and exact covariance reconstruction

The fixed Bessel probability kernel has the Gaussian--Gamma representation
with shape `b` and rate m, where `0<b<1` and `m>0`. Thus its centered noise
W has covariance `(b/m)I`. This is finite for the explicit point prior in
the candidate, regardless of moment hypotheses available for other priors.

For the general covariance Q_p with p>=1, direct inversion gives per
coordinate

    Q_p^(-1)=[[h^(-p-2),h^(-p-1)],
               [h^(-p-1),2h^(-p)]],

    B_p=Q_p'/2
       =[[ (p+2)h^(p+1),-(p+1)h^p/2],
           [-(p+1)h^p/2,p h^(p-1)/2]].

The positive rescaled determinant of B_p is `(p^2+2p-1)/4`, as stated.
Multiplication gives

    trace(B_p Q_p^(-1))=d(p+1)/h,
    Q_p^(-1)e_v=(h^(-p-1),2h^(-p)),
    B_p Q_p^(-1)e_v=(1,(p-1)/(2h)),
    e_v^T Q_p^(-1)B_p Q_p^(-1)e_v=p h^(-p-1).

At p=1 these reduce to the candidate's two identities (C1).

## 2. Score identities and admissible integration by parts

For f_h=G_(Q_p(h)), its score is exactly `s_f=-Q_p^(-1)z`.
The observed density g_h is the law of `Z_0+(0,W)` with independent
centered noises. Therefore

    integral g_h |s_f|^2_(B_p)
       =trace(B_p Q_p^(-1))
            +(b/m)trace((Q_p^(-1)B_p Q_p^(-1))_(vv))
       =d(p+1)/h+dbp/(m h^(p+1)).

Gaussian-score conditional Jensen gives

    I_(B_p)(g_h)<=I_(B_p)(f_h)=d(p+1)/h.

The cross integral is finite by Cauchy--Schwarz with these two bounds.
Since `D s_f=-Q_p^(-1)`, a smooth cutoff calculation gives

    integral g_h s_f^T B_p grad log g_h
       =-integral g_h div(B_p s_f)
       =trace(B_p Q_p^(-1)).

The cutoff error tends to zero using the finite second moment of this
particular g_h and the already finite score integral. No general-prior
moment condition is inserted into the auxiliary theorem.

Expanding the squared score difference now gives exactly

    I_rev(h)=dbp/(m h^(p+1))-d(p+1)/h+I_(B_p)(g_h),
    0<=I_(B_p)(g_h)<=d(p+1)/h.

This independently reconstructs both (C5) and (C8), including their signs.

## 3. Sharp power threshold and smooth approximation

For `h^p<=bp/[2m(p+1)]`, the preceding identity implies

    dbp/(2m h^(p+1))<=I_rev(h)<=dbp/(m h^(p+1)).

The weighted integral at zero is therefore infinite precisely when
`theta<=p`, and finite for this prior when `theta>p`. The p=1 cutoff
`h<=b/(4m)` and constant in the candidate are correct.

Replacing the point prior by a centered full-phase Gaussian with covariance
epsilon I gives f_(h,epsilon)=G_(Q_p(h)+epsilon I). At each fixed positive
h, the densities, their first derivatives, and the corresponding Bessel
convolutions converge pointwise as epsilon tends to zero. All denominators
are strictly positive. Hence the relative-Fisher integrands converge
pointwise. Fatou on `(h,x,v)` transfers the divergent limiting integral
to failure of any bound uniform over these smooth priors. A singular-prior
restriction therefore does not rescue the forbidden carrier replacement.

## 4. Scope and consequence for the new ledger

The comparison `f_h<=C(mh^p)^(-b)g_h` has the wrong orientation to estimate
the g_h-carrier score difference by its f_h-carrier version. The candidate
also retains this limitation when mentioning the power-perspective carrier
`g_h r_h^q`; no unproved removal of that ratio factor appears.

At the stable natural exponent `p=2/sigma`, the proposed weight exponent
`pb=p-1` is strictly below p. Its failure follows directly from the exact
point-prior calculation. This does not restrict other methods that use
physical-time evolution, keep the ratio factors, or compare different
gradients with their own paid auxiliary entropy.

In particular the possible shift-entropy estimate for
`J grad log g_h-grad log g_h` concerns a different score difference and
does not contradict this obstruction. Any use of it must still retain
the Bessel transport commutator of the actual physical equation.
