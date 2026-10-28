# A direct Haar-start argument reaches the explicit high-Lp threshold

Date: 2026-10-28. Author: /root/counterprobe.
Status: short strengthening/simplification; independent audit requested.
Uses HLP (448a25a6f758a90e2b65e20e5d66d95ed338e542) and HLS
(ef6e812718d24144ccf55dd2c7dd389838b408bc) without changing either source.
The threshold p_* below is the large explicit HLP threshold, NOT 2.

## HLE1. Full-block concentration avoids an additional mixture index

For the Haar-started actual law of HLS, at any positive operational time u,
HLS2.3 gives
    E[-cos(n_j Y_u)]>=m(1-exp(-a c_sigma n_j^sigma u)).
Since n_j=M^j and u>0,
    C_u:=sum_(j>=1) exp(-a c_sigma M^(j sigma)u)<infinity.
Consequently the ORIGINAL, unshifted averages from HLP3 satisfy
    E S_N(Y_u)>=m-m C_u/N.
For all sufficiently large N this is at least 3m/4. Since S_N<=1,
the same level set E_N={S_N>=m/2} therefore has mass at least
    (m/4)/(1-m/2)=theta/2.                                  (HLE1.1)

HLP3's Haar bound and neighborhood radius are deterministic properties of
E_N and do not use its law. Hence they remain exactly
    |E_N^(ell_N)|<=2pi exp(-gamma N),
    ell_N=m/(8M^N), gamma=m^2/64.
At a focal time T use u=A_T>0. The lower threshold on N may depend on T;
this does not matter for divergence in every neighborhood of T.

Repeat HLP5--6 with theta/2 as the endpoint mass lower bound, and adjust
the fixed choices R,kappa by a harmless structural amount. All initial
supports, moment bounds and translations remain uniform in T. This gives
the original threshold p_*=1+log(M)/gamma from ONE focal component per
rational rectangle. The extra delta_k mixture in HLS5 is unnecessary for
this shorter proof, though its previously audited argument remains valid.

## HLE2. The equality p=p_* also gives divergence

The focal time slabs are
    J_N(T)=[T-kappa ell_N,T-kappa ell_N/2].
Because ell_(N+1)=ell_N/M and M>=3, these slabs are pairwise disjoint.
The mass-cell selection of HLP6 gives a fixed spatial cell K_* and an
infinite subsequence N_k. At p=p_* its lower bound becomes
    integral_(J_N(T) times K_*) p_T(t,x)^(p_*) dx dt >=c>0
for all N=N_k, with c independent of k. Summing these disjoint slabs,
all eventually inside any given left neighborhood of T, proves infinite
p_*-energy there. For p>p_* the earlier exponentially growing bound
already applies, or use local inclusion L^p into L^(p_*).

The same positive countable mixture over rational rectangles therefore
has no open L^p patch simultaneously for every p>=p_* (finite p), with
smooth compact initial phase density and global L^q occupation for q<2.
Applying HLB's separately source-checked Borel-kernel superposition
preserves this strengthened property because it preserves all phase
marginals. The external existence theorem is only needed for that last
state-coefficient upgrade.

This is still far from the L2 issue: p_* is the large explicit constant
in HLP1.1. Neither its equality case nor the simpler Haar-start proof
creates an immutable spatial tag or a classical Holder counterexample.

