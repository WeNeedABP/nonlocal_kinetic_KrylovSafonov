# Root audit of the subunit determinant entropy and noise-band estimate

Date: 2026-11-17 UTC. Reviewer: /root.
Frozen QUD26 v1:
notes/fourier_subunit_determinant_entropy_and_optimized_noise_band.md,
blob aeeb8c9a16962b33ba3f7f5910300f9e21757a11.
Verdict: NO_GAP_FOUND in the stated moment, positive-noise-band and
failed spatial-scaling scope. No density or communication gain is proved.

Root read the full frozen note and reconstructed all signs, exponents
and bounds. The complete MPE, NME, HMP, LME, NPB and NML dependencies
had already been read. Root suggested investigating q<1 and checking
its spatial interpolation; this dependence is disclosed. The written
calculation was independently audited after it was frozen.

## 1. Moment compatibility and global integrability

Let A_p=E_y<V>^p>=1. Centering bounds M_p by C A_p and determinant
arithmetic-geometric mean bounds det(C)^(r/2) by C A_p^(dr/p).
Thus b+dr/p<=q gives both H<=C(m A_p)^q and
H M_p^b<=C(m A_p)^q. Weighted Holder with exponent kq/r>d
integrates this uniformly from the exact joint moment of X and V.
The observation noise contributes only its declared kth moment.

For D>=8, r=1/(3D), p=7 and k=1, b+Dr/p=2/3+1/21=5/7<q,
k>Dr/q, and p+k=8<D+2sigma. The fixed-dimensional rebuild caveat
is indispensable and correctly retained.

At fixed positive ridge, the full covariance production needs only
the conditional second moment, paid since b>2/p. The normalized
third tensor needs M_p^(1/(p-2)), paid since b>1/(p-2).
The complete moment flux vbar H is also integrable. Bounded relative
Student derivatives control the heat and output cutoff terms.
This verifies the stated positive-parameter legality without assuming
an unrecorded uniform density maximum.

## 2. Complete subunit heat square

Substitute t=q-1=-r into MPE/NME's heat form. Dividing its negative
by r gives

    q ell^2+r ell tau-r tau^2/4
                       +(1/2)||B||^2+|b_l|^2.

Completing the ell square and separating the trace-free part of B
gives exactly QUD8's W. The trace coefficient is
1/(2d)-r/(4q), strictly positive if r<2/(d+2).
Thus W controls all displayed variables, and E_a=r int H W>=0.
The original q>1 heat sign is reversed. The equality threshold and
the indefinite range below it are stated correctly.

The uniform upper bound for E_q and its nonnegativity imply the
finite heat variation QUD10 with BOTH auxiliary endpoints retained.

## 3. Physical signs, third flux and ridge

For H=m^q det(C)^(r/2), material differentiation cancels mean
compression because q+r=1. The remaining terms are the positive
(r/2)H tr(C^(-1)B), negative tensor divergence, and positive
r zeta H tr(C^(-1)G) in QUD11. Spatial integration gives QUD12
with its exact signs. The full natural drift sector then gives
the positive inverse-pressure production in QUD13.

Differentiating (H/m)C^(-1) yields the exact normalized coefficient
[-r ell+(r/2)tau]Id-B. Its norm is bounded by C sqrt(W).
The full normalized third tensor is bounded by
(d+1)(D0 M_p)^(1/(p-2)), using the displayed small/large split.
Young against heat, then against D0 with exponent 2/(p-2)<1,
gives eta^(-s)chi^(-b) H M_p^b with
s=(p-2)/(p-4) and b=2/(p-4). No spatial width enters.

The ridge bound follows from zeta^2 D0<=d zeta and Cauchy--Schwarz
under H. Since K_q=r int H W, its square-root coefficient is
sqrt(r d zeta E_q K_q), exactly as displayed.
The two metrics are used only once.

## 4. Positive noise-band estimate

After absorbing chi=r c_R/8, the physical inequality is
c P_q<=E_t+2eta K_q+C(1+eta^(-s)).
Integrating physical time uses E_end-E_start<=C, since E_q is
nonnegative and uniformly bounded at both true endpoints.

Optimizing eta gives Pbar<=C(1+Kbar^u), u=s/(s+1).
Raising to 1/u and integrating auxiliary age, then using the
finite heat variation, gives int_0^A Pbar^(1/u)<=C.
Holder yields the normalized band average C A^(-u).
No moving-noise derivative has been omitted: each positive tensor
estimate is taken at fixed auxiliary age, followed by integration.

## 5. Interpolation, Gaussian limit and exact lack of gain

With omega=1/(2-rd/2), the positive determinant budget carries
weight 1-omega, and the negative budget carries weight omega.
The determinant exponents cancel. The resulting density exponent
is exactly q_out=1+omega(1/d-3r/2)>1 under r<2/(3d).
Holder on the full age/time/output measure gives QUD24.

At fixed positive Gaussian age, the actual smoothed mass and first
two moments converge as the Student width and ridge vanish.
Their kernels are bounded and the actual second moment is finite.
Fatou therefore passes the negative determinant bounds and the
positive/interpolated estimates to that Gaussian observation.
The Gaussian noise itself has NOT been removed.

For a in [R^2/2,R^2], the Gaussian kernel is bounded below by
c R^(-d) on a displacement ball of radius 2R. Integrating its
resulting density lower bound over y in B_R proves QUD25.
The inferred ball exponent is

    -omega[3rd/2+1/(p-3)]/q_out <0.

The elementary probability convolution bound has smaller smoothing
cost. The concrete p=7,r=1/(3d) values 15/22,3/11 and their
difference 9/22 check exactly. Taking a formal parameter limit
does not turn this deficit into a gain or provide uniform constants.

The scoped positive result is the full conservative subunit entropy
ledger with a uniform-width inverse-pressure noise-band budget.
The failed spatial scaling test is equally part of the conclusion.
A monotone scalar reparametrization flips physical and heat signs
together; that observation is limited to such reparametrizations
and is not a general impossibility claim.

Internal written audit only; not formal or external expert verification.
