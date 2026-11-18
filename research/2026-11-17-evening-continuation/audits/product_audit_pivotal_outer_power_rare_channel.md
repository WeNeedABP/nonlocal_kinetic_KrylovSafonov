# Independent audit of the pivotal outer-power rare-channel test

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: PAG28 v1, notes/receiving_pivotal_amplification_outer_power_rare_channel.md.
Candidate blob: f2896742dc613e5627d6068b0c97fbc2d18d9169.
Verdict: **NO_GAP_FOUND in the stated finite-channel source scope**.

## Native model and exact majority factors

The common finite-state chain is a genuine bounded martingale model. At R the two jumps change f0 by plus or minus 1/2 with total rate one, so Gamma f0=1/4. With balanced I and rare initial probability epsilon, the mean initial reservoir is indeed (1/2)epsilon(3/4)=3epsilon/8.

The conditional k-copy product retains ONE original bit. The majority polynomial is affine in the jumping coordinate; its drift is zero and its jump is the pivotal coefficient times that coordinate jump. Disjoint endpoint supports persist at every genuine receiver. A failure of the correct majority requires at least m+1 initially rare coordinates, so the initial majority reservoir and its complete integrated bracket are O_k(epsilon^(m+1)).

At B^k all I=0 copies were initially rare, while every I=1 copy is H. Thus the original masses and squared-majority quantities are exactly

    P=(1+epsilon^k)/2, Q0=epsilon^k/8, Q1=1/2.

At the all-R state the pivotal derivative is d_k=choose(2m,m)/2^(2m); the actual single-block bracket density is epsilon^k d_k^2/8. Multiplication by the genuine degree-one power first variation gives exactly

    p d_k^2 2^(-1-2p) (1+epsilon^k)^(1-2p) epsilon^(kp).

No prior, source, or derivative factor is missing.

## Time integration and Gaussian approximation

On the all-R event at time t the source persists with factor exp(-kt). Conditional on all copies initially rare, G0 remains a [0,1]-valued martingale of mean 1/2, hence its second moment remains between 1/4 and 1/2. The lower bound for the integrated source on [0,1/k] is therefore valid, with constants depending on fixed p,k. Since kp<m+1 for p<=1/2 and k=2m+1, this is an obstruction to retaining the unweighted native exponent through the separate outer-power pairing.

The Gaussian-channel approximation can place the typical C state a fixed distance from a tiny cluster of the four other states, choose the common width so that its leakage into the cluster is o(epsilon), and choose the cluster diameter smaller still. On a fixed standardized product neighborhood the asserted densities and source have the stated comparable factors. Degree-one homogeneity cancels the common Gaussian-density scale on integration. The common smooth field can interpolate the finite values with disjoint endpoint supports; no full-stable kinetic realization is claimed.

The note correctly states that the actual signed current in this particular model has favorable convex birth. The conclusion concerns the separately estimated positive quadratic debt, not failure of a complete current and not the target.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
