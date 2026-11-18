# A full-stable three-height interval current with nonpositive receiving cost for every auxiliary row

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **FIO28**, version 2.
Version 2 states the arbitrary-finite-upper-row scope explicitly; no estimate or construction changes.
Status: a complete ONE-TIME common-field current obstruction. It includes the true interval optimizer, its KKT label derivatives, every stable mark, and arbitrary increment-even positive auxiliary rows, each with a finite upper bound that may be as large as desired and may depend on A. It is not a native fixed-future-strip failure profile or a target counterexample.

The result rules out promoting OIC's two-source current theorem to arbitrary populations using only the instantaneous capped-coordinate/original-equation data. A native time-integrated argument remains a distinct possibility.

## 1. The experiment and the exact three decisions

Work in one velocity and one position dimension, with the full mark measure

    nu(dh)=|h|^(-1-sigma)dh,  0<sigma<2,

and the unit Gaussian on the TWO-dimensional phase space. Fix a small positive spatial separation eta, independent of the large parameter A. The three source phases are

    z_b=(-eta,-1),   z_n=(0,0),   z_f=(eta,A).        (FIO1)

They lie on three different spatial slices, so their entire velocity receiver profiles can be prescribed by one common smooth field. Put

    m_b=1/2,  m_f=exp(-A),  m_n=1/2-exp(-A),
    L=exp(-A^2/64).                                  (FIO2)

All statements below are for A sufficiently large. The immutable original bit assigns b to color zero and n,f to color one; its two priors are exactly 1/2. The far source's mass decays faster than every polynomial, so no unweighted moment growth is being hidden in that source.

For the template use a global coordinate cap delta=0.95 and interval length ell=1. The source coordinate values are

    b: (u_0,u_1)=(0.5,0),
    n: (u_0,u_1)=(0,0.5+L),
    f: (u_0,u_1)=(0,0.9).                            (FIO3)

Section 8 rescales and translates the active coordinate values to arbitrary small caps and to an interval length arbitrarily close to twice the cap.

At output Y write p_j=m_j g(Y-z_j). The current minimizing decision for the FULL interval risk has exactly three possibilities:

    E_b={p_b>p_n+p_f}:                (c_0,c_1)=(0.5,0.5),
    E_m={p_f<p_b<=p_n+p_f}:           (c_0,c_1)=(0.5-L,0.5+L),
    E_f={p_f>=p_b}:                   (c_0,c_1)=(0.1,0.9). (FIO4)

This follows by evaluating the decision derivative between the three breakpoints. All these decisions lie inside [ell-delta,delta]=[0.05,0.95]. Ties have Gaussian measure zero and do not affect the formulas.

For a receiving center z and an own-coordinate height v, define the ACTUAL old-decision cost

    Psi_0(z,v)=int g(Y-z)(v-c_0(Y))_+ dY,
    Psi_1(z,v)=int g(Y-z)(v-c_1(Y))_+ dY.              (FIO5)

The other coordinate is zero on each prescribed receiver slice, so these are the complete receiving costs there, not lower approximations to a reoptimized experiment.

Let S_j be the source's value of Psi_i. The exact source costs are

    S_b=L P_b(E_m)+0.4 P_b(E_f),
    S_n=L P_n(E_b),
    S_f=0.4 P_f(E_b)+(0.4-L)P_f(E_m).                (FIO6)

Here P_j denotes the source Gaussian N(z_j,Id). Therefore the integrated interval risk is

    E=m_b S_b+m_n S_n+m_f S_f.                       (FIO7)

## 2. True KKT tangents and uniform Gaussian estimates

Let t_j be the backprojected derivative in the source's own coordinate, with the genuine KKT slope at its zero-loss kink. Write

    Z_bn,f=int min(p_b,p_n+p_f)dY,
    Z_bf=int min(p_b,p_f)dY.

Then

    m_b t_b=Z_bn,f,
    m_f t_f=Z_bf,
    m_n t_n=Z_bn,f-Z_bf.                             (FIO8)

The last identity is the exact balanced-tail KKT relation. In particular, it does not assign zero derivative to the dominant far-red atom.

As A tends to infinity,

    Z_bn,f -> Z_0=int min((1/2)g(Y-z_b),(1/2)g(Y-z_n))dY>0,
    Z_bf <=sqrt(m_b m_f) exp(-|z_f-z_b|^2/8).         (FIO9)

The first assertion follows by dominated convergence for the overlap: the far Gaussian leaves every compact set and its mass also tends to zero. The second is the elementary Gaussian Hellinger bound min(p,q)<=sqrt(pq). Thus t_b,t_n remain bounded below by a positive constant, while the weighted far tangent is exponentially small.

The event E_f is the likelihood half-space p_f>=p_b. Put D=z_f-z_b and R=|D|. Its signed Gaussian distance from z_b+(0,h) is

    R/2+log(m_b/m_f)/R - (D_v/R)h.

Since D_v=A+1 and log(m_b/m_f)=A-log 2, this gives, for all large A,

    sup_(|h|<=A/4) P_(z_b+(0,h))(E_f)
                                      <=C exp(-A^2/32), (FIO10)
    sup_(h>=A) P_(z_n+(0,h))(E_f^c)
                                      <=C exp(-A^2/32). (FIO11)

The constants are independent of A. A slight enlargement of the constant absorbs the fixed eta. Exact exponents are not important; 1/32 is strictly greater than 1/64.

On a fixed small velocity neighborhood of z_b or z_n, the probabilities of E_m and E_b, respectively, converge to positive probabilities for the near blue/red binary experiment. Gaussian differentiation under the fixed event also gives uniformly bounded first and second center derivatives. Contributions from E_f, including two center derivatives, are O(A^2 exp(-cA^2)) there. Consequently

    c L<=S_b,S_n<=C L,
    m_f S_f<=C exp(-c A^2),
    c L<=E<=C L,                                    (FIO12)

and the centered second velocity differences of Psi_0(z,0.5) near z_b and Psi_1(z,0.5+L) near z_n are bounded in absolute value by C L h^2.

For the far source set F=E_b union E_m={p_b>p_f}, a half-space. Then

    (0.4-L)P_f(F)<=S_f<=0.4P_f(F).                   (FIO13)

On |h|<=r_0/A, its probability at z_f+(0,h) is comparable to P_f(F), and the second velocity derivative of its source cost is bounded by C A^2 P_f(F). This is the standard Gaussian tail estimate obtained by differentiating g and bounding the second conditional Gaussian moment on a half-space at distance O(A). It follows directly from the one-dimensional normal projection of D. No regularity of a source density is needed.

## 3. Smooth receiving profiles with NONPOSITIVE old-decision curvature

We now construct one smooth own-coordinate profile v_j(h) on each source's full velocity line, with v_j(0) equal to its source height. The opposite coordinate is zero on that line. Each profile will satisfy

    A_j(h):=Psi_i(z_j+(0,h),v_j(h))
             +Psi_i(z_j-(0,h),v_j(-h))-2S_j <=0      (FIO14)

for EVERY h. The use of a sublevel, rather than insisting on equality, is deliberate. Convexity in the receiving height allows smooth interpolations to stay in the same sublevel.

### Blue profile

Near h=0 set

    v_b(h)=0.5-C_b L h^2,

where C_b is a fixed sufficiently large constant. Choose a fixed r_b>0 small enough that C_b r_b^2<1/2. On |h|<=r_b, the height lies in [0.5-L,0.5]. In this interval the own cost decreases linearly in height with slope P_z(E_m union E_f), which is bounded below at the nearby blue centers. The second-difference estimate after FIO12 therefore proves FIO14 for this local profile when C_b is large enough.

The constant height 0.5-L is also feasible throughout |h|<=A/4: its cost is (0.4-L)P_z(E_f), exponentially smaller than S_b by FIO10 and FIO12. Smoothly interpolate from the local profile to this constant on r_b/2<=|h|<=r_b. Both paired profiles satisfy FIO14, and the same even interpolation weight is used at h and -h, so convexity preserves it.

Keep height 0.5-L up to |h|=A/8. Smoothly decrease it to 0.1 by |h|=A/4 and keep 0.1 thereafter. During the transition every height is at most 0.5-L, so its cost is bounded by (0.4-L)P_z(E_f). At height 0.1 the loss is identically zero for every old decision. Thus FIO14 holds globally. This profile is even and obeys

    D_b(h):=v_b(h)+v_b(-h)-1<=0,
    int |D_b|nu <= C[L+A^(-sigma)],
    int [(v_b(h)-0.5)^2+(v_b(-h)-0.5)^2]nu
                                  <=C[L^2+A^(-sigma)]. (FIO15)

The near-zero h^2 behavior makes these complete stable integrals legal.

### Near-red profile

Near zero use the same construction,

    v_n(h)=0.5+L-C_n L h^2,

on a fixed sufficiently small neighborhood. The own cost there is (v_n-0.5)P_z(E_b), with probability bounded below. The C L h^2 center bound again proves FIO14 for a fixed large C_n. Smoothly lower the profile to 0.5 on a fixed annulus around zero. The height 0.5 has identically zero loss for every decision.

For h<0 keep height 0.5 after that local transition. For positive h let

    v_n(h)=0.5+0.4 chi(h/A),

where chi is a fixed smooth increasing cutoff, zero on (-infinity,1] and one on [2,infinity). This formula starts beyond the local transition. For h>=A the cost of height 0.9 is at most 0.4P_(z_n+(0,h))(E_f^c), exponentially smaller than S_n by FIO11. The negative receiver has height 0.5 and zero cost. Convexity therefore preserves FIO14 throughout the transition and at all larger marks.

The paired curvature obeys

    D_n(h)=0.4 chi(|h|/A)-2L

outside the fixed local transition. In particular,

    int D_n nu >=c_sigma A^(-sigma)-C L,
    int (D_n)_- nu<=C L,
    int [(v_n(h)-(0.5+L))^2
                  +(v_n(-h)-(0.5+L))^2]nu
                                  <=C[A^(-sigma)+L^2]. (FIO16)

The positive lower bound uses all |h|>=2A, where D_n=0.4-2L. The negative local part is O(L min(h^2,1)).

### Far-red profile

Near zero put

    v_f(h)=0.9-C_f A^2 h^2

on |h|<=r_f/A, with fixed C_f sufficiently large and r_f sufficiently small. Keep the height above 0.8 there. In this height range the derivative of the own cost is exactly P_z(F), while FIO13 and its local second derivative estimate give the required paired cost upper bound. Thus FIO14 follows.

Smoothly interpolate to the universally zero-loss height 0.5 on r_f/(2A)<=|h|<=r_f/A, and keep 0.5 outside. The interpolation uses even weights and stays in the convex receiving-cost sublevel. This profile is even and satisfies

    D_f<=0,     int |D_f|nu<=C A^sigma,
    int [(v_f(h)-0.9)^2+(v_f(-h)-0.9)^2]nu<=C A^sigma.
                                                               (FIO17)

The source mass m_f=exp(-A) and its true tangent make these large local rates harmless in all the weighted estimates below.

## 4. The complete original-PDE current is negative for EVERY q

Choose fixed original comparison values

    k_b=k_f=lambda,   k_n=Lambda,

constant in the mark at the indicated source. The contrast Lambda/lambda will be chosen sufficiently large, depending only on sigma and the fixed profile constants. These values extend to one smooth source-dependent original row within [lambda,Lambda].

Give each occupied source its original material time jet

    T u_j= -L_(k_j)u_j
           =-(k_j/2) int D_j(h)nu(dh).               (FIO18)

The common raw-field realization is discussed below; this is a genuine original-row time contribution, not an auxiliary q substitution.

Using the true KKT tangents, the COMPLETE frozen-observation current is

    J=(1/2)sum_j m_j int q(z_j,h) A_j(h)nu(dh)
          -(1/2)sum_j m_j k_j t_j int D_j(h)nu(dh).   (FIO19)

Every term is absolutely integrable at this smooth fixed snapshot for each bounded q. The finite upper bound is arbitrary and may depend on A. Since A_j<=0 for every sender and every mark, the first line is nonpositive for EVERY such positive increment-even auxiliary row, including a row selected by the full backprojected cost. No numerical upper bound on q enters this sign conclusion. If one instead allows an unbounded row, only the extended nonpositive physical integral is asserted when it is defined; absolute integrability is not inferred from smoothness alone.

By FIO8--17, for constants independent of A,

    sum_j m_j k_j t_j int D_j nu
       >= Lambda c_0 c_sigma A^(-sigma)
            -lambda C_b A^(-sigma)
            -C(Lambda+lambda)L
            -C lambda A^sigma exp(-cA^2).            (FIO20)

Choose one finite Lambda/lambda large enough that the first coefficient exceeds twice the second. After this FIXED contrast has been chosen, let A tend to infinity. Then

    J<=-c A^(-sigma),          E<=C exp(-A^2/64).      (FIO21)

The Gaussian width here is fixed, kappa=1 in the physical velocity direction. Therefore no structural bound

    J>=-C kappa^sigma E

can hold for this class of instantaneous full-interval experiments. A complete positive fractional-score reserve minus that width term is consequently impossible at this same unrestricted instantaneous scope. This is stronger than a fixed sign-row test: q cannot repair FIO21, because every q-weighted receiving curvature is already nonpositive.

## 5. Useful native-size bookkeeping

The same profiles give the UNWEIGHTED bounds

    sum_j m_j int |D_j|nu <=C[A^(-sigma)+L],
    sum_j m_j int [(Delta_+u_j)^2+(Delta_-u_j)^2]nu
                                  <=C[A^(-sigma)+L^2]. (FIO22)

The near and blue assertions are FIO15--16. The far contribution is at most C exp(-A)A^sigma, which is smaller than A^(-sigma) for large A. The KKT-weighted versions follow because 0<=t_j<=1.

Thus a later analysis of a smooth convex raw-coordinate transform can use an actual second-order increment budget. Such a transformation must still retain its genuine original-PDE Bregman source; FIO22 alone does not authorize replacing its time jet by FIO18.

For the sharp outward row q=qlo when D_j<=0 and q=qhi when D_j>0, with qlo<lambda and qhi>Lambda, each occupied source has

    b_q u_j=(1/2)int(q-k_j)D_j nu>=0.

With a fixed margin in these two row bounds it also has the corresponding strict absolute paired-curvature drift. The profiles stay in their own positive endpoint branches along the full source velocity lines, so no hidden opposite-endpoint hinge remainder is needed for this assertion.

This confirms that FIO21 does not arise from merely assigning an incompatible high row at negative curvature. A continuous selector can approximate the sharp one; its genuine small selector/barrier error must be kept, and can be made smaller than the strict negative margin at a fixed A. A full future-strip law is not thereby constructed.

## 6. A single common classical field, and optional localization

The three spatial slices in FIO1 are distinct. Prescribe u_0=v_b(v+1) and u_1=0 on the blue slice, and prescribe u_1=v_n(v), respectively v_f(v-A), with u_0=0 on the two red slices. The smooth bounded profiles can be extended in x by a partition through disjoint low and high spatial neighborhoods; the two red neighborhoods may be connected by a same-color interpolation.

After the affine active-coordinate transformation in Section 8, choose a small constant range buffer B and set on these slices

    W=delta-B-u_0          on the low slice,
    W=1-delta+B+u_1        on the high slices.

The cap margin allows all raw values to remain in a fixed compact subinterval of [0,1]. Interpolate W through the central range between colored neighborhoods. Then the actual shifted hinges of W are exactly the prescribed own coordinates on EVERY velocity receiver of each occupied source. No coordinate depends on the Gaussian output or on an independently refitted prior.

Choose the original row k smooth in x with the three source values above, and set the material time derivative to satisfy the original equation at the snapshot. This supplies a genuine common classical field and original time jet. It does not supply a solution on a fixed future strip. If bounded time extensions are desired, a bounded smooth saturation of the assigned time derivative realizes it at time zero without claiming the original equation at later times.

One can also localize the construction at a very large velocity radius R_A. Lower all coordinates to zero there; every old receiving loss stays zero or decreases, so A_j<=0 persists. The extra original hinge remainder and original tangent are O(Lambda R_A^(-sigma)). Taking R_A, for example, a sufficiently high fixed power of A makes this o(A^(-sigma)). This is an explicitly paid localization error, not a dropped full-tail term.

## 7. Actual limits of the obstruction

The source priors are balanced, the field is common, all receiver values are genuine, the original coefficient contrast is fixed before A grows, and the full stable integral is retained. The far cohort even has bounded moments of every fixed order.

Nevertheless, this is ONE snapshot. It is not proved to arise at an interior time of the repository's original near-cap initial investigation, to satisfy its original equation on a fixed future strip, or to retain the native small initial deficit throughout such a strip. A signed time-integrated correction using that additional native evolution remains possible. The authoritative Hölder target is not refuted.

In particular, the result does not invalidate OIC28's two-source theorem. The third, much higher endpoint height changes the old optimizer far away, while the near pair supplies an order-one KKT tangent for a very small risk gap. The profiles exploit precisely that additional structure.

## 8. Arbitrarily near-cap active values and compact phase rescaling

The template values are not essential. Fix b>0 and s>0, and replace EVERY active own-coordinate height v by b+s v, while keeping the opposite coordinate exactly zero. Replace the cap and interval length by

    delta_new=b+0.95s,      ell_new=2b+s.

Every old decision threshold c_i becomes b+s c_i. On the actual axes,

    (b+s v-(b+s c_i))_+=s(v-c_i)_+.

Thus the full loss, receiving curvatures, original current and risk scale by s, the KKT tangents are unchanged, and the sign conclusion remains. Taking b/s large makes every active original coordinate and every decision threshold as close to the cap as any FIXED structural fraction permits, with ell_new/delta_new approaching two. Choose b,s so delta_new<1/4 to fit the actual shifted-hinge conventions. A strict range-buffer margin is available because all active template heights are at most 0.9<0.95.

This does not create the vanishing native initial error required by the research problem; a fixed near-cap fraction is not an alpha-dependent fidelity proof.

If a fixed compact phase set is desired for the instantaneous experiment, scale both source phase coordinates by 1/A and use covariance A^(-2)Id. Physical velocity currents scale by A^sigma, while the width factor becomes kappa^sigma=A^sigma. Since E remains exponentially small, the failure of a width-only lower bound persists. The spatial slices stay distinct. This is a change of the declared one-time observation experiment, not an assertion about a native elapsed-time law.

Provenance: IKT28 v1 0a198ac6b3e9c6d9287ebe4e779022cd0bef0828 supplies the actual optimizer/KKT convention; OIC28 v1 fc03d505f744b2256b97706c4003babb44bb4435 proves the distinct two-source theorem. Root proposed testing cost-equal profiles in material_time's three-height scaling. The larger exponential gap L, all-mark receiving SUBLEVEL profiles, arbitrary-q sign, exact KKT budgets and common-field proof are derived here. The earlier numerical zero-cost probe receiving_interval_zero_cost_probe.py motivated the test but is not used as evidence for FIO21.

Fixed research deadline: 2026-11-18 04:39:15 UTC.

Version provenance: exact v1 is preserved at versions/receiving_full_interval_nonpositive_cost_current_obstruction_v1.md, blob 9c61ca2a50d8eb0af13049b1a35395316123637e. The finite-upper-row clarification was requested in the independent audit.
