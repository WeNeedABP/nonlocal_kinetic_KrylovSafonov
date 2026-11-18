# The full interval optimizer: balanced kink slopes and an exact two-source fractional reserve

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **IKT28**, version 1.
Status: exact general KKT identities and a complete TWO-EQUAL-SOURCE current lemma. The extension to general populations and the target remain open. This is the full optimized interval loss, not the minimum of two fixed squared feature channels.

## 1. A risk whose supporting losses ignore low original coordinates

Let u_0,u_1 be the two actual BSH/SAC bounded coordinates, with

    0<=u_i<=delta,  u_0 u_1=0.

Fix delta<ell<2delta. At a Gaussian output Y define

    B_ell(mu_Y)=inf_(c_0+c_1=ell)
       int[(u_0-c_0)_+ +(u_1-c_1)_+] dmu_Y,

    ell-delta<=c_i<=delta,                           (IKT1)

where dmu_Y=g_Gamma(Y-z)mu(dz) is the SAME actual population. These losses are exactly interval losses for the signed label u_1-u_0 on the actual union of the two coordinate axes. Their independent-coordinate extension in IKT1 is useful: all coordinate derivatives are nonnegative.

EVERY permitted supporting loss and coordinate derivative vanish at a source with u_i<ell-delta. Thus, by taking ell=(2-eta)delta with a fixed small eta>0, all active original coordinates are at least (1-eta)delta. This is a literal support assertion. It does not say that their excess u_i-c_i is close to its own cap.

At a true box receiver u_0=u_1=0, every loss is exactly zero. No additional receiving removal debit is created. The actual jump sender loss remains in the native generator.

The coarse original near-cap mixture has positive normalized risk B_ell/[(2delta-ell)]. The bounded-feature fine face follows as in BSH: if one coordinate vanishes throughout the good latent set, select its threshold ell-delta and the other threshold delta, making every good loss zero.

## 2. Exact optimizer balance for a general population

For a current minimizing decision c=(c_0,c_1), select

    gamma_i(z) in partial (u_i(z)-c_i)_+,

with gamma_i=1 above its threshold, zero below, and a value in [0,1] at equality. The KKT condition permits the selection

    int gamma_0 dmu_Y = int gamma_1 dmu_Y = m_Y.       (IKT2)

At an interior decision this is the usual zero derivative in c_0, with c_1=ell-c_0. At the endpoint c_0=delta, no source lies strictly above that threshold, so its lower available slope is zero. The endpoint optimality condition says that the available cap-atom slope can reach the opposite tail mass, hence one can choose equality. The other endpoint is identical. At zero risk all slopes may be chosen consistently with these conditions; no positive mass is manufactured.

Using (u_i-c_i)_+=gamma_i(u_i-c_i), one obtains

    B_ell=int(gamma_0 u_0+gamma_1 u_1)dmu_Y-ell m_Y,
    0<=B_ell<=(2delta-ell)m_Y.                        (IKT3)

The measures gamma_0 mu_Y and gamma_1 mu_Y have equal mass. Any coupling Pi_Y of them consequently gives the exact static representation

    B_ell=int[u_0(z_0)+u_1(z_1)-ell] dPi_Y,           (IKT4)

whose integrand is nonnegative because each selected value is at or above its own threshold. This is an OUTPUT-DEPENDENT algebraic matching of the actual tails. It is not a new physical prior, a receiver-dependent field, or permission to refit a process.

For fixed source weights the loss is jointly convex in the entire coordinate vector and the decision. Minimizing over its convex decision set therefore gives a convex function of the live-coordinate vector. This produces favorable optimizer birth in a finite label update. It must be retained when comparing with fixed-channel examples such as LHM/ZLC.

For smooth regularizations the same claims use their legitimate smooth loss and KKT derivative, including any penalty used to make the optimizer unique. The nonsmooth formulas below can alternatively be read directly at finite atomic populations. A full general population current must keep the actual selected envelope derivative and its convex birth; IKT2 does not by itself price the coefficient-weighted KKT remainder.

## 3. Two equal sources and their ACTUAL label tangent

Take two phase atoms z_0=-d and z_1=d with masses 1/2, after a harmless common translation. Observe with a positive covariance Gamma. At source zero let (u_0,u_1)=(a,0), and at source one let (u_0,u_1)=(0,a), where

    ell/2<a<=delta,
    L=2a-ell>0,
    A=sqrt(d^T Gamma^(-1)d),
    c=Phi(-A).

The two output densities have equal weights. The genuine optimal interval pins its lower or upper endpoint to the dominant source label. The risk is exactly

    E=int B_ell dY = L c.                             (IKT5)

On the half-space where source zero is the minority, its own loss is L and its own-coordinate derivative is one. On the complementary half-space its loss is zero at a kink. The correct kink derivative is NOT zero: KKT balance forces it to be the posterior opposite/own density ratio. Consequently its source-coordinate tangent, integrated against its source Gaussian before its mass 1/2, is

    t_0=int min(g_0,g_1)dY=2c.                       (IKT6)

The same holds for source one. This factor is also checked by differentiating E=(a_0+a_1-ell)c separately in a_0 and a_1. Ignoring the dominant-source kink would give the wrong native time term.

For a physical mark w, set

    v=L_phys^T Gamma^(-1)d/A,
    t=v.w,
    c_plus=Phi(-A+t), c_minus=Phi(-A-t).

At source zero its own-coordinate receiver increments are e_plus and e_minus, with arbitrary allowed actual receivers. The contribution from that same coordinate to the OLD actual optimizing loss is bounded below by

    G(c_prime,e)=c_prime(L+e)_+ +(1-c_prime)e_+.       (IKT7)

The other coordinate's receiver loss is nonnegative and is retained in the full current; discarding it is favorable. IKT7 is an equality when no opposite-coordinate loss is created. It remains a lower bound at genuine opposite-endpoint receivers and at the true zero-feature box receiver.

For any 0<=t_0<=1, direct one-dimensional convex minimization gives

    inf_(e in R)[G(c_prime,e)-t_0 e]
                           =L min(c_prime,t_0).      (IKT8)

The minimum is reached at e=0 or e=-L. Allowing all real e only weakens the bound relative to the bounded actual receiver set.

## 4. A favorable complete paired current for EVERY actual even row

Let the actual native drift satisfy b u_i>=0 at the two occupied source states. The exact current contains the favorable term 2c b u_i for each source, plus the compensated receiving loss with source tangent 2c. At source zero the paired receiving expression is therefore bounded below by

    L K_A(t),

    K_A(t)=min(Phi(-A+t),2c)
              +min(Phi(-A-t),2c)-2c.                (IKT9)

There is no assumption q=k. Each actual increment-even q(z,w)>0 multiplies this same lower bound; source rows may differ.

The scalar K_A is nonnegative for every t. By symmetry take t>=0. Then Phi(-A-t)<=c<=2c. If Phi(-A+t)>=2c, IKT9 equals Phi(-A-t)>=0. Otherwise it equals

    Phi(-A+t)+Phi(-A-t)-2Phi(-A)>=0,

because this symmetric Gaussian-CDF average increases with t when A>=0. Thus

    J_complete>=0                                  (IKT10)

at this two-source snapshot, with ALL physical marks, all actual receiver coordinate values, the exact optimizer kink slopes, and any nonnegative native coordinate drifts included. The strict SAC absolute-curvature reserve is additional favorable input; it has not been spent.

This conclusion does not mean the risk is recomputed independently after each individual receiver jump. The computation uses the first variation at the ORIGINAL actual current population, as required for its law derivative. A separately reoptimized two-particle functional is a different observable and need not satisfy IKT10.

### Fractional score size

If q>=q_min>0, then for A sufficiently large,

    int K_A(v.w) |w|^(-d-sigma)dw
                         >=c_(d,sigma) c |v A|^sigma. (IKT11)

Indeed restrict |v.w| to [s_1/A,s_2/A] in the projected stable integral, with 0<s_1<s_2<log 2. Uniform Gaussian tail ratios give

    K_A(s/A)/c -> 2cosh(s)-2>0.

The complete one-dimensional projection identity and the actual row lower bound then yield IKT11. For bounded A its possibly missing positive quantity is at most a fixed multiple of kappa^sigma E, where kappa^2=tr(L_phys^T Gamma^(-1)L_phys).

Let omega be the positive source/output LOSS measure for this interval risk, so omega has total mass E. Its full source fractional moment satisfies

    int |L_phys^T Gamma^(-1)(Y-z)|^sigma d omega
        <=C E[|L_phys^T Gamma^(-1)d|^sigma+kappa^sigma].
                                                               (IKT12)

To prove this, decompose the Gaussian source noise into its normalized d-projection N and an independent orthogonal Gaussian. Conditional on the minority half-space, N is a one-dimensional Gaussian conditioned above A; its sigma moment is at most C(A+1)^sigma. The covariance of the remaining projected noise is bounded by L_phys^T Gamma^(-1)L_phys, and |v|<=kappa. This gives IKT12.

Combining IKT10--12, the two-source COMPLETE current has a genuine bound

    J_complete>=c_* M_sigma-C_* kappa^sigma E.        (IKT13)

This has the form required by FLC28, without an unpriced low-excess source at this snapshot. The constants depend on the fixed row bounds, d and sigma, and not on the excess L>0. It is precisely the true optimizer kink that prevents the low-excess harmonic-mean construction from invalidating this statement.

The Gaussian score moment and every full mark are integrable at a fixed floor. If a particular nonsmooth coordinate realization creates an infinite favorable convex birth, the lower inequality is read by increasing finite-annulus/convex regularization. No negative infinite term is separately subtracted.

## 5. Unequal masses: exact formulas, no promoted sign

For arbitrary positive source masses m_0,m_1, keep source heights a_0,a_1 with L=a_0+a_1-ell>0. Let c_i be the Gaussian probability that source i is the minority at the actual output decision. Then

    Z=int min(m_0g_0,m_1g_1)dY=m_0 c_0+m_1 c_1,
    E=L Z,
    t_i=Z/m_i=c_i+(m_(1-i)/m_i)c_(1-i) in [c_i,1].   (IKT14)

These t_i are the TRUE backprojected KKT coordinate tangents. The same receiver formula IKT7 and minimization IKT8 give the exact lower paired expression

    L[min(c_i,+,t_i)+min(c_i,-,t_i)-2c_i].             (IKT15)

It is not automatically nonnegative sourcewise. Unequal populations must retain the actual original-PDE material term, any strict SAC |delta^2 u_i| reserve, and the actual row selected by the curvature. Assigning an arbitrary high row at a negative paired coordinate curvature may be incompatible with that declared native row and its original comparison coefficient.

There is no claim here that arbitrary unequal-source or multi-height populations satisfy IKT13. They are the next tests. A genuine extension would need the output-dependent balanced tail matching IKT2--4, its coefficient-weighted KKT term, and all old-decision receiving gains. The equal-source snapshot is not a closed class under the physical evolution.

## 6. Why this is a different gate

LHM and ZLC concern a minimum of two fixed squared feature channels. Their true label tangents are the derivatives of those fixed powers. In IKT1 the dominant source has zero loss but a NONZERO KKT kink derivative, and its outward receiver births are part of the physical current. Replacing that derivative by zero or by the minority indicator erases the mechanism in IKT8--10.

The present result therefore repairs a possible misclassification of the full interval approach as already ruled out. It does not establish its general variable-row current. The exact target remains unresolved.

Sources: BSH28 v1 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3; SAC28 v1 0a22dbb8a01d3f61706da22733dc219b4af7ee5f; FLC28 v2 293c164493fe52c2a5ad313c9d32cfc1dc6e42a0. General KKT balance, the receiver minimization, exact equal-source current and unequal-source tangent formulas are derived here.

Fixed deadline: 2026-11-18 04:39:15 UTC.
