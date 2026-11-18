# Independent audit of ECD29 v1

18 November 2026. Frozen proof **e25b67fff3666d50ffe6b176a1807824a2f5d4b1**. Verdict: **NO_GAP_FOUND** for the endpoint comparison, optimum prior heat scale, and abstract sharpness example. The first statement assumes a valid original unconditioned comparison at the specified two observations and deterministic clock. The Gaussian construction is a statistical experiment, not a construction of an original kinetic law.

## Actual retained and discarded observations

If \(K_m\) is the common observation kernel for observation \(m\), then \(\eta_i^m=(1_{C_i}P_i)K_m\), \(f_i^m=(1_{C_i^c}P_i)K_m\), and \(P_i^m=\eta_i^m+f_i^m\), even when the terminal event depends on the entire trajectory. Their masses are \(s_i,1-s_i\) at both observations. The positively homogeneous map \(T(x,b)=xb/(x+b)\), with value zero at the origin, is increasing on the closed positive quadrant. Thus \(\Delta_m=B_P^m-B_\eta^m\ge0\), and substituting \(B_P^m=B_\eta^m+\Delta_m\) in the original comparison gives (1) with its positive coarse deletion term and negative terminal deletion term. Fixed, independent Gaussian increments of the prior heat add their means and variances, giving the stated deterministic clock sum. The note separately qualifies the argument for hidden random clocks.

For retained and discarded populations of tilted masses \(R,S\), the posterior of the whole measure is \((Ru_R+Su_S)/(R+S)\). The variance formula for that two-component mixture gives the exact increment
\[
 S u_S(1-u_S)+\frac{RS}{R+S}(u_R-u_S)^2.
\]
On the other hand the proposed tangent upper bound per unit output is
\[
 S[(1-u_S)u_R^2+u_S(1-u_R)^2]
 = S[u_S(1-u_S)+(u_S-u_R)^2].
\]
Subtracting leaves \(S^2(u_R-u_S)^2/(R+S)\ge0\). This also handles \(R=0<S\) with any chosen \(u_R\), \(S=0<R\), and zero mass in both by the stated convention. Taking the two slopes at most one gives \(\Delta_1(b)\le(1-s_0)+e^b(1-s_1)\). Write \(b=a-\log(s_1/s_0)\). Homogeneity gives \(B_\eta^m(b)=s_0B_Q^m(a)\); translation commutes with the prior heat. Divide (1) by \(s_0\), drop its nonnegative coarse gain, and the charges in (4) are exactly \((1-s_0)/s_0\) and \(e^a(1-s_1)/s_1\). A rare deletion has odds \(e^{-\log s_i}-1\sim-\log s_i\), as asserted.

## Calibration over priors

Since \(T(x,b)=\inf_{u\in[0,1]}(u^2x+(1-u)^2b)\), integrating and allowing the constant Bayes decision gives \(B_P^0(a)\le T(1,e^a)=F(a)\). Identical coarse observations attain this for every \(a\). For \(V>0\), expansion of \(-(b-a+V)^2/(4V)\) in the Gaussian kernel gives
\[
 S_Vg(a)=e^{a/2-V/4}\big(G_V*(e^{-\,\cdot/2}g)\big)(a),\qquad
 G_V(x)=(4\pi V)^{-1/2}e^{-x^2/(4V)}.
\]
With \(f(b)=e^{-b/2}F(b)=[2\cosh(b/2)]^{-1}\), the normalized upper bound is \(e^{-V/4}(G_V*f)(a)/(2\cosh(a/2))\). The convolution of two nonnegative symmetric decreasing functions is symmetric decreasing, as follows by applying the interval intersection formula to their layer cakes. Thus the maximum is attained at zero, and equals \(S_VF(0)/2\). This also holds by direct evaluation when \(V=0\). Positivity and continuity cover bounded clocks. For large \(V\), \(\int f=\pi\), so dominated convergence in the last integral gives the more precise calibration
\[
 \frac{S_VF(0)}{2}\sim\frac{\sqrt{\pi}}{4\sqrt V}e^{-V/4}.
\]
This confirms the variance, exponent, and factor-of-two convention in (6). The lower bound pertains to the maximal possible coarse experiment; an arbitrary coarse pair can have smaller overlap.

A positive mixture of priors with finite nonzero total debit produces a weighted average of the pointwise normalized bounds and cannot exceed their supremum. If the respective charges are \(d_0,d_1>0\), the inequality \(d_0+e^a d_1\ge2e^{a/2}\sqrt{d_0d_1}\) gives the stated upper estimate with factor \(1/\sqrt{d_0d_1}\). It is an upper bound at general unequal charges, with no claim of simultaneous equality in the two constituent inequalities.

## Independent coordinates and the conditioning scale

For a finite total clock \(V=\sum_j V_j>0\), the full log likelihood under \(P_0\) is \(Z=\sum_j(\sqrt{2V_j}Y_j-V_j)\sim N(-V,2V)\). Under \(P_1\) it is \(N(V,2V)\), by the specified coordinate shifts. Hence \(B_P^1(a)=E_0F(a+Z)=S_VF(a)\) and the trivial coarse observation gives \(B_P^0=F\), irrespective of the fixed reveal order. Both color errors of the single sign classifier are \(q_V=\Phi(-\sqrt{V/2})\). As its squared decision loss equals its misclassification loss, the variational representation of \(T\) bounds \(B_P^1(a)\) by \(q_V(1+e^a)\) for every \(a\).

The retained original paths use opposite open half-lines in \(Z\), so the conditioned terminal laws are disjoint and the coarse conditioned laws still agree. Directly from \(dQ_i/dP_i=1_{C_i}/(1-q_V)\) the trajectory relative entropy is \(D(Q_i\Vert P_i)=-\log(1-q_V)\). The normal tail gives \(q_V\sim e^{-V/4}/\sqrt{\pi V}\); the entropy, sign-rule debit, and maximal prior heat therefore match in exponential and polynomial order. The example is at the order of the absolute threshold, with no assertion that its leading constant equals the optimal heat constant. Replacing the terminal observation by the score plus independent \(N(0,\varepsilon^2)\) noise gives a strictly positive observation kernel. Apply that same channel to the original and retained records. The unconditioned Brier can only increase under this garbling, so the initial comparison still holds; the retained sign errors tend to zero by dominated convergence since the score has no atom at zero. In particular the normalized conditioned Brier can be made as small as desired at a fixed clock.

I checked the displayed normalization against the cited PBS29 v1 **208b71a3c871059dfeadddb36c26dec525af736c**, CHB29 v1 **9b98e47240abd426029b7097b24ac028823cd1d3**, and TKH29 v1 **de834fc8372a05a0fb96099c6ce5b2cd486bbc49**. The endpoint derivation itself uses only the shared original observations, the stipulated heat inequality, and the true terminal events. It supplies no missing multi-horizon comparison for the native kinetic families.
