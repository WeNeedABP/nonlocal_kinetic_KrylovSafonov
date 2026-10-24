# A finite-label physical-time flux budget

Version FLF1,2026-10-24. Written by root; self-checked candidate, separate review pending. This is an exact full-kernel calculation for un-killed actual cutoff laws in d=1 and1<sigma<2. It does not supply the fixed continuous velocity smoothing required by GP3, and is not a projected occupation theorem.

## FLF1 — Statement and notation

Let mu_t,0<=t<=T, be a globally defined actual process law from a deterministic initial phase point, with the full lambda-stable baseline and a finite remainder above a positive microscopic cutoff. The kernel is increment-even and bounded between lambda and Lambda relative to |w|^(-1-sigma). Use the Gaussian S_h and matrices B_h,M_h of gaussian_potential_entropy.md, frozen1250a73807037f7152c27bba472effe6ada60165. In particular its covariance is

    Sigma_h=c[[h^3/6,-h^2/3],[-h^2/3,h]],
    (Sigma_h^(-1))_vv=3/(ch),
    Schur_v(B_h)=c/18.

Independently choose a static label eta taking the two values -a,+a with probability1/2, where a>0 is arbitrary. Put

    p_i(t,z)=(1/2) S_h mu_t(z-(0,i*a)),  i=-1,+1,
    p=p_-+p_+,  b_i=p_i/p,
    q=a(p_+-p_-)=pU,
    I_h(t)=integral p partial_x U
          =-integral q partial_x log p.

All these quantities are defined at h>0. The Gaussian convolution is positive and smooth, |U|<=a, and its L1 derivatives justify the displayed integration by parts. There is a constant independent of a, the microscopic cutoff and all coefficient complexity such that

    integral_0^T integral_epsilon^1 I_h(t) dh dt
       <= log2+18T log2+C_(c,sigma) Lambda T,
       0<epsilon<1.                                      (FLF1.1)

The flux is the ordinary-entropy transport defect of this two-point velocity convolution. It is not the Bessel flux of GP4, and it is not being substituted for it.

## FLF2 — Conditional entropy has the exact unweighted transport derivative

Define the negative conditional label entropy

    R_h=integral sum_i p_i log b_i,
    -log2<=R_h<=0.

The original physical transport of p_i has the extra term i*a*partial_x p_i. The common Gaussian commutator is M_h-c partial_vv. The variational derivative of R with respect to p_i is log b_i. Therefore the contribution of the label transport is exactly

    sum_i integral log b_i * i*a*partial_x p_i
       =-sum_i integral i*a*p_i*partial_x log b_i
       =integral q partial_x log p
       =-I_h.                                           (FLF2.1)

For a common constant diffusion matrix D, define

    E_D=sum_i integral p_i (grad log b_i)^T D grad log b_i >=0.

Thus the formal physical identity, with C_h denoting the original collision contribution, is

    partial_t R_h=-I_h-E_(M_h)+c E_(partial_vv)+C_h.       (FLF2.2)

There is no random conditional-variance weight in FLF2.1. For comparison, writing R=integral p Phi_a(U), the Bernoulli entropy has Phi_a''(U)=1/(a^2-U^2), which cancels the conditional variance a^2-U^2 exactly.

## FLF3 — Prior-uniform positive collision bound

Let Z be the observation of the original state plus (0,eta) plus the independent S_h Gaussian, and let ell_i(z)=-log b_i(z)>=0 be its posterior log loss. The original jump contribution is

    C_h=E integral k(Z_original,w)
             [ell_eta(Z)-ell_eta(Z+(0,w))] |w|^(-1-sigma) dw.
                                                               (FLF3.1)

The coefficient remains at the original state. At large jumps the positive contribution is at most Lambda E ell_eta(Z)<=Lambda log2.

For small jumps, the following bounds are uniform in every prior and in a. For each integer j>=1,

    E ell_eta(Z)^j
       =integral p sum_i b_i |log b_i|^j <=C_j.

The joint observation law of (eta,Z), translated vertically by u, has likelihood-ratio second moment at most exp(3u^2/(ch)). Indeed this holds conditionally on the finite label by Gaussian-channel data processing, and then after averaging over that unchanged label. Consequently

    E ell_eta(Z+(0,u))^2 <= C exp(3u^2/(2ch)).

Evenness allows the centered second difference in w in FLF3.1. Transfer it onto the Gaussian kernel, holding the original state and label fixed. Taylor's integral formula and the Gaussian second-score norm

    [E |partial_vv S_h(G)/S_h(G)|^2]^(1/2)=sqrt2*3/(ch)

bound its absolute contribution by C Lambda w^2/h when |w|<=sqrt(h). This argument uses Cauchy--Schwarz against the shifted log loss just estimated; it differentiates neither the kernel coefficient nor the posterior.

Splitting the stable integral at sqrt(h) gives

    C_h<=C_(c,sigma) Lambda h^(-sigma/2).             (FLF3.2)

Only this upper bound is needed. It is integrable over h in(0,1) because sigma<2. No absolute bound on the untruncated negative collision part is asserted.

## FLF4 — Auxiliary dissipation, rigorous label regularization and integration

At each fixed physical time both label measures evolve under the same auxiliary B_h diffusion. Their conditional entropy therefore satisfies

    -partial_h R_h=E_(B_h),
    c integral_epsilon^1 E_(partial_vv) dh
       <=18 integral_epsilon^1 E_(B_h) dh<=18log2.    (FLF4.1)

Here is a regularization that also justifies the singular entropy derivatives. Independently flip the observed sign label with probability delta in(0,1/2), keeping the original static eta shift in the observation. The two new label subdensities are

    p_i^delta=(1-delta)p_i+delta p_-i,
    b_i^delta=(1-2delta)b_i+delta.

Their posterior probabilities lie in[delta,1-delta], so the conditional-entropy derivatives are bounded. Their physical collision identity still has the log-loss form FLF3.1 with this noisy label, and every log-loss moment bound in FLF3 is uniform in delta. The auxiliary entropy and vertical-energy bound FLF4.1 are unchanged in size.

To identify the transport limit, let c_delta=1-2delta. The posterior mean of the noisy numerical label is U_delta=c_delta U and its covariance with the original static eta is c_delta(a^2-U^2). Its conditional entropy transport term is consequently

    -integral p A_delta(U) partial_x U,
    A_delta(U)=c_delta^2(a^2-U^2)/(a^2-c_delta^2 U^2).

For h>0 both original posterior probabilities are positive, so |U|<a, 0<=A_delta<=1, and A_delta tends to1. For h>=epsilon, the Gaussian score identity gives a prior-uniform bound integral p|partial_x U|<=C_(epsilon,c) a. Dominated convergence therefore passes this signed transport integral on the fixed physical/auxiliary rectangle.

For the noisy label, integrate its bounded-derivative physical chain rule as in FLF2.2. Discard only the nonnegative M_h dissipation. The physical entropy endpoints cost at most log2, FLF3.2 pays the positive collision term, and FLF4.1 pays the negative vertical Gaussian term. Pass delta to zero at fixed epsilon to obtain FLF1.1. Spatial cutoffs are removed using finite first phase moments of the actual stable law (sigma>1) and bounded labels; no second moment of the actual velocity is required. The initial-point and microscopic-cutoff constants do not enter any of the budgets.

## FLF5 — Why this does not close the continuous-noise flux

A finite label has bounded conditional entropy and yields the exact unweighted transport defect. Its convolution is only a finite sum of translates, so it does not regularize velocity singularities. In particular the separate ordinary-entropy negative Gaussian term in the GP rectangle has not been paid for p here. The result cannot replace the fixed Bessel or continuous velocity smoothing in GP3/SVE.

Nor does an unweighted summation of independent-bit entropy budgets create continuous smoothing at finite cost. If independent binary bits have probabilities p_j and sum_j H(p_j)<infinity, then sum_j min(p_j,1-p_j)<infinity. After subtracting their deterministic majority values, Borel--Cantelli implies that only finitely many rare bits occur almost surely. Whenever the numerical series is defined, its law then has countable support. Thus a continuous bit-series needs infinite total entropy. The present bound has no decay in the bit amplitude a and gives no summable replacement.

The concrete remaining possibility is an amplitude-sensitive physical-time estimate, or a compensator for continuous-label information that retains the actual lower diffusion bound. Neither is proved here. The exact target remains unresolved.
