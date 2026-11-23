# Actual headroom exposes the positive raw receiving credit on negative curvature

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HNG37**.
Status: proved full-mark raw negative-part estimate and finite-annulus
actual-optimizer credit. Independent audit requested. The signed
material price, complete outer receiving term and removed copy are
not declared paid by this result.

## 1. Exact sources and what is new

Use HCC37, `repair_joint_hinge_complete_current_and_raw_optimizer.md`,
exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with independent
audit `652943deb2e74e2d1736b35bb0d978ae25e29c83`; HSL37, exact
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`; KHG37,
`repair_knapsack_curvature_headroom_and_exact_raw_gain.md`, exact
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`; and HOC37, exact
`cf6aa27d153c094cf6489bedb5f551953ed97780`.

The raw harmonic-mean observation was independently communicated by
the potential agent and is recorded, with its limitation, in HGA37,
`eeb86a3ccff22bb074d303ad97b78a186ce001ff`. Its complete proof is
given below. FOA37, `deb1c513c5ee68d50119e7c7a89df67818d9356e`,
was read in full; HOC proves the covariance monotonicity and noise
averaging for the present hinge risk rather than silently importing
the fixed-filter Brier decision. The inherited RTO/CFC/RFC sources
and matching audits were read in the earlier derivations.

The new use of actual optimality is specific. On negative active-cap
curvature, the RAW receiving expression has only an old squared-risk
negative part. Therefore cancellation during output and covariance
averaging can be priced by an Osgood error. KHG's positive raw-value
surplus then gives a positive receiving credit before those averages,
without selecting a different row for each observer realization.

## 2. One law, its actual old decision, and a full paired raw increment

Use the actual HSL hinge law on a fixed classical/annular/positive-age
stage. Assume H>4L. The fields h_i=f_i+u are nonnegative, their caps
are complementary, and the old loss is

    P_i(z,y)=(1-h_i(z)/L-s_i theta_N(y))_+,
    phi_N(z,y)=sum_i P_i(z,y)^2,
    s_0=1, s_1=-1.

The unique balanced old theta_N belongs to [-1,1]. At each source
there is at most one nonzero hinge. Let K=K_(Gamma_N), e=y-z and
define the literal paired raw density

    R_N(z,y,w)
      =K(e-L_t w)phi(h(z+L_t w),theta_N(y))
       +K(e+L_t w)phi(h(z-L_t w),theta_N(y))
       -2K(e)phi(h(z),theta_N(y)).                    (N1)

Thus A_N(z,w)=int R_N(z,y,w)dy is the RAW second difference of
the backprojection Psi_N, and Abar=E_N A_N. All receiving heights
and both original physical directions are present. There has been
no material/source completion in N1.

Where one cap f_i is strictly below H, choose that active index i(z).
Where both equal H take the negative-curvature set empty. On the
controlled annulus E define

    E_-(z)={w in E: d(z,w)=delta_w^2 f_(i(z))(z)<0}.

This set is independent of the revealed observer. If all source
hinges vanish, N1 is nonnegative for every output and every mark,
so such sources require no estimate even when they are in E_-.

## 3. Raw negative curvature gives a squared-amplitude lower bound

Fix z,y,w in E_- and suppose the sender hinge P_i=p>0. Then
h_i(z)<2L. Negative curvature and the nonnegative receiving heights
give

    h_i(z+L_t w)+h_i(z-L_t w)<2h_i(z)<4L.

Since H>4L, both receivers have the same active cap i; their wrong
hinges vanish. With the SAME old output decision put

    x_+=1-h_i(z+L_t w)/L-s_i theta_N(y),
    x_-=1-h_i(z-L_t w)/L-s_i theta_N(y).

Their exact sum satisfies

    x_++x_-=2p+|d(z,w)|/L>=2p.                       (N2)

Write the Gaussian ratios as

    r_+=K(e-L_t w)/K(e)=exp(-B+A),
    r_-=K(e+L_t w)/K(e)=exp(-B-A),
    B=kappa_N^2|w|^2/2,
    A=kappa_N w dot xi_N(z,y),
    xi_N=kappa_N^-1 L_t^T Gamma_N^-1 e.

For positive r_+,r_- and x_++x_->=2p,

    r_+(x_+)_+^2+r_-(x_-)_+^2
       >=4p^2/(r_+^-1+r_-^-1)
        =2p^2 exp(-B)/cosh(A).                       (N3)

Indeed (x_+)_++(x_-)_+>=2p, and weighted Cauchy--Schwarz gives
the first inequality. This includes arbitrary threshold crossings.
Subtracting the old loss in N1 gives

    (R_N)_-
       <=2K(e)p^2[1-exp(-B)/cosh(A)]
       <=C K(e)p^2 min(B+A^2,1).                     (N4)

The last scalar estimate follows from a quadratic expansion when
B+A^2<=1 and the bound by one otherwise. At p=0 the left side
is zero, as already observed. Hence N4 holds globally after summing
the sender hinge squares, with no omitted inactive receiving birth.

## 4. Full stable integration and honest observer averaging

Let dm=nu(dw)/2. The full stable integral of the last bound in N4 is
at most

    C kappa_N^sigma int mu(dz)int K(e)phi_N(z,y)
                                      (1+|xi_N|^2)^(sigma/2)dy.

Both endpoints are integrable because 0<sigma<2. In particular the
bound is independent of the controlled annulus, and includes every
small and large mark in its negative-part majorant.

Put beta=sigma/2 and omega(x)=x[log(C/x)]^beta, omega(0)=0, with
C fixed sufficiently large. The bounded loss phi<=4 and Gaussian
own-noise exponential moment give the exact old-loss estimate

    int mu K phi_N(1+|xi_N|^2)^beta<=C omega(F_N).

The trial theta=0 gives F_N<=1. HOC's direct hinge data-processing
argument makes F_N increasing under each independent future Poisson
covariance addition; kappa_N^sigma is decreasing. Association,
followed by concavity of omega and the actual inverse-clock moment,
therefore proves

    N_raw:=E_N int mu(dz)int_(E_-(z))dm int dy (R_N)_-
       <=C E_N[kappa_N^sigma omega(F_N)]
       <=(C/tau)omega(Fbar), tau=T-t.                 (N5)

No row is selected after observing N. The actual prior and the
current fields are independent of that separate observer. This
inequality also bounds E int_(E_-) (A_N)_- by Jensen, but the
stronger density-level form N5 will be retained.

## 5. Allocate a genuine surplus beyond KHG's original headroom

Fix all row parameters BEFORE constructing the actual law, as in
KHG. Let r_ref<=Q_0, kappa_h>0, delta=delta_0-2kappa_h, and
r_0=r_ref+kappa_h. Write

    Q_ref=Q_0+kappa_h,
    Q>=Q_0+2kappa_h,
    B_extra=Q-Q_0-2kappa_h>=0.                       (N6)

Thus r_0>=kappa_h and Q-r_0>=kappa_h+B_extra. This is a fixed
finite upper-bound enlargement, not a limit in which physical
tightness and coarse constants are assumed uniform in Q.

At each active source let lambda>=0 be KHG's actual RAW dual
multiplier and g=Abar-lambda d. Its exact gain G over r_0 is

    G=int_E[(Q-r_0)g_++r_0 g_-]dm
                       +lambda(c-int_E r_0 d dm).

The two box margins and full-curvature slack imply the sharper
allocation

    G>=kappa_h int_E|Abar-lambda d|dm
       +lambda(eta+kappa_h J_full)
       +B_extra int_(E_-(z))(Abar)_+dm.              (N7)

For the last term use g=Abar+lambda|d|>=Abar on E_-. The original
kappa_h absolute variation and lambda-curvature terms use the
first kappa_h of each box margin; B_extra uses only the additional
positive-branch margin. They are disjoint portions of the SAME
exact gain, so N7 does not double count KHG.

At the minimal enlarged upper bound B_extra=0 the additional credit
vanishes. One can alternatively spend a fraction of the original
gain for such a credit, but N7 deliberately preserves its entire
original allocation.

## 6. A covariancewise and outputwise positive receiving credit

Define the literal nonnegative raw receiving surplus

    P_raw=E_N int mu(dz)int_(E_-(z))dm int dy (R_N)_+.

At each source and mark the identity Abar=E int R_N gives

    (Abar)_+>=E int(R_N)_+dy-E int(R_N)_-dy.

This elementary signed identity is what permits the average to be
undone here; it is not the false general inequality
|E A_N|>=E|A_N|. Integrating N7 and using N5 yields

    int G dmu
       >=int [kappa_h int_E|Abar-lambda d|dm
                         +lambda(eta+kappa_h J_full)]dmu
          +B_extra P_raw-(C B_extra/tau)omega(Fbar).  (N8)

Thus the actual covariance-averaged raw optimizer supplies the full
positive old-output receiving surplus on negative active-height
curvature, at a subcritical risk Osgood cost. This credit may be
tested against a concrete native outer-current term while the
original raw-variation and multiplier-curvature resources remain.

All identities are first asserted on the fixed finite physical
annulus and positive observation-age stage where KHG constructs
the actual law. N5 is uniform under annular enlargement. No limit
of the selected laws or passage of the positive credit through an
unproved singular-face compactness argument is asserted.

## 7. Complete-current insertion and the remaining signed price

On the SAME actual prior, heights, old decisions and observer rule,
KHG's exact comparison reads

    Fbar'=Complete_current(q_0)+int G dmu.

Inserting N8 is therefore legitimate and retains the literal
removed covariance copy inside Complete_current(q_0). One may
also insert HOC's source/core/outer decomposition of that comparison
current; its separate small-mark Osgood cost is then added once.
No q_0 history is substituted for the actual optimized history.

This result still does not pay the sourcewise signed material
price p_source c. That price is first order in the height derivative,
while N5 and the new error are squared-risk bounds. KPC37,
`04c65fd1da832c500f6ba10e79693a0df949782f`, records why headroom
alone cannot bridge those orders. A successful use of P_raw must
identify a genuine native relation to the retained receiving/source
or copy terms. N8 supplies an additional honest resource for that
comparison, not the comparison itself.
