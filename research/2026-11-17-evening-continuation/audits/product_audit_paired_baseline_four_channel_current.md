# Independent audit of the paired-baseline four-channel local test

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: PBF28 v1, notes/receiving_paired_baseline_four_channel_current_test.md.
Candidate blob: fbdd21671139edd748e0a772e2d1b3ffb08f0c97.
Verdict: **NO_GAP_FOUND in the stated face, receiving-secant, and LOCAL quadratic scope**.

## Faces and genuine receiving deletion

The strict BSH range buffer gives f_i<=1-epsilon_0. Hence w(f)=epsilon_0/(1-f) lies in [epsilon_0,1], is increasing and convex, and satisfies w w''=2(w')^2.

At an actual zero-feature box receiver the original-color Q and P channels lose precisely the same measure. The derivative of (Q-eta)^p-(P-eta)^p is p[(P-eta)^(p-1)-(Q-eta)^(p-1)]>=0. The finite receiving secant therefore has the asserted favorable sign, including its endpoint and time-atomic interpretation.

If one endpoint feature vanishes on the entire good set, its paired good channels coincide. The inequality Q^p-P^p<=(Q-P)^p and weighted Holder give the stated baseline-free fine estimate. Coarse conditional Jensen yields positive weighted original-color masses from E(1-f_i)<=C epsilon_0. Compact initial supports and Gaussian positivity then give a strictly positive coarse product, while the baseline mass tends to zero. No time-varying conditional normalization is used.

## Complete quadratic reconstruction

The exact local weighted forward equation is

    Q_t=q Q_yy-2q partial_y J+q K+B,
    P_t=q P_yy.

The ratio-two identity and Cauchy--Schwarz give K>=2J^2/Q. Integration by parts of the cross term has the positive sign 2q (partial_y F_Q)J.

Differentiating F=(Q0^p-P0^p)(Q1^p-P1^p) directly gives

    V=p(1-p) sum_i D_other(X_i g_i^2-Y_i h_i^2)
                                         -2p^2 A0 A1,

including BOTH negative baseline diagonal terms and every baseline contribution in the cross term. Also

    partial_y log F_Qi=(p-1)g_i+p A_other/D_other.

Writing J_i=t_i Q_i yields the exact lower quadratic
2q p sum_i X_i D_other(t_i^2+t_i H_i), minimized at t_i=-H_i/2. This proves PBF10--12 independently of the supplied symbolic script.

For configuration A I obtain V=-1, H0=H1=-1/2, and native minimum -1/4, so the total is c-5/4. For B I obtain V=3, H0=-3/2, H1=3/2, and native minimum -9/4, so the total is 3/4-3c. No scalar c satisfies both nonnegative inequalities.

## Common-population realizability and limits

In A the two weighted atom masses are equal, giving Q score zero, while the original masses 1/4 and 3/4 give P score one. The mean weight is 3/8, and epsilon_0=3/32 gives Q/P=4. The reconstructed labels 7/8 and 5/8 obey their cap. The common t=1/4 jets saturate K=2t^2 Q.

In B the original masses are equal, while weights 1/4 and 3/4 give Q scores plus or minus one and mean weight 1/2. Epsilon_0=1/8 again gives Q/P=4, with labels 1/2 and 5/6 below the cap. The stated t values plus or minus 3/4 attain the corresponding minima. At p=1/2 the actual common convolution scale multiplies every quadratic by a positive scalar and leaves the signs unchanged.

Using distinct normal slices permits these values and directional jets in one common smooth pair of disjoint endpoint fields. A local time jet can set b f_i=0 at the atoms. This proves local compatibility without asserting a full output-integrated negative sign, a complete stable-row realization, the exact global BSH barrier, or a native fixed future strip. Those limits are correctly explicit. The favorable faces and receiving secant survive the failed scalar-copy quadratic.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
