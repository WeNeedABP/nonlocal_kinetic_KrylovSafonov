# Unrevealed large physical marks retain a finite-jump Hellinger reserve

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **ULR34**.
Status: exact conditional finite-rate entropy/source calculation. It
supplies a positive velocity-jump reserve on the original law, subject
to the finite-stage chain-rule and conditioning conventions below.
Its quantitative kinetic communication consequence remains open.

## 1. Why the filtration matters

FTO34, `challenge_finite_marks_truncated_observer.md`, exact blob
**e67725d2a70b3bd3d83873231afdd826e67d2521**, treats a revealed original
large clock atom by a finite entropy difference. Its relative loss
estimate is valid, but concavity does not permit replacing that finite
difference by its supporting derivative from below.

Here the observer reveals ONLY the small exogenous clock Q<=L. The
physical large clock Q>L is averaged in the current conditional law.
It consequently contributes the ordinary infinitesimal population
pairing with the current first variation. That is a different, explicitly
declared entropy experiment. It is not an inequality between the two
experiments obtained for free.

The physical process, its coefficient rows and every physical mark
remain unchanged. Only the sigma field on which the observed incoming
populations are conditioned has changed.

## 2. Large-clock compensation survives small-clock conditioning

Let the original exogenous Poisson measure be N(dt,dQ), with

    nu_a(dQ)=c_a Q^(-1-a)dQ,  0<a=sigma/2<1,
    N_small=N restricted to Q<=L, N_big=N restricted to Q>L.

The original construction exposes future increments of N independently
of its actual past, and uses an actual predictable endpoint row
P_(t,history,Q) at each original atom. Its endpoint randomness does not
enter the independent future exogenous clock. These are the original
clock/row conventions, not a new Markov assumption about the physical
state.

Fix a finite physical horizon and a bounded nonnegative cylinder
functional B of the SMALL clock, first using only finitely many finite
Q-bands. The martingale Y_t=E[B|F_t] is the small-clock Poisson Doob
martingale. It has jumps only at the selected small-clock atoms. If M
is a localized compensated LARGE physical-jump test, then

    [M,Y]=0.                                           (ULR1)

There are no simultaneous distinct Poisson atoms, and these martingales
have no continuous martingale parts. The product formula makes MY a
local martingale. Localization and testing by B therefore preserve the
large physical compensated identity under every such clock tilt.
Monotone-class approximation of bounded clock functionals and
disintegration extend it to the complete small clock on the finite
horizon. Bounded original-past multipliers may be included throughout.

Thus, conditional on the revealed small clock, the LARGE physical
endpoint compensator is still

    dt 1_(Q>L)nu_a(dQ) P_(t,actual history,Q)(dw).       (ULR2)

The row remains an actual predictable history-dependent row. It is not
made deterministic by this conditioning. The argument also retains
independent strictly future small-clock atoms used by the observer.
It does NOT condition on future large marks or their endpoint seeds.

This is the same orthogonal-clock argument written completely in TGI2,
`research/2026-11-01-window/carrier_packing_two_gaussian_hidden_innovation.md`,
exact blob **3cdccb87071b0249e698fd0e8bfe9e56ac13dc46**. Its TGI1--2 were
read for this specific input. The present split is the original
exogenous Q split, so no new thinning of a native physical row is needed.
Approximation through finite small bands avoids any appeal to an
unproved representation of a full infinite-clock martingale.

## 3. Common Gaussian branch at the ORIGINAL exogenous Q

On the actual variance mark Q, suppose the inherited endpoint density
has the certified form

    P_(z,Q)(dw)=f_(z,Q)(w/sqrt(theta_(z,Q)))
                                  gamma_(theta_(z,Q) I)(w)dw,
    f_(z,Q)>=a_->0,       c_- Q<=theta_(z,Q)<=c_+ Q.     (ULR3)

The normalization and evenness are those of the original row. Then
for every z,Q,

    P_(z,Q)>=c_* G_Q,
    G_Q(dw)=gamma_(c_- Q I)(w)dw,
    c_*=min(1,a_-(c_-/c_+)^(d/2))>0.                  (ULR4)

Indeed gamma_theta/gamma_(c_-Q) is at least
(c_-Q/theta)^(d/2). Define the actual residual probability row by

    P_(z,Q)=c_*G_Q+(1-c_*)R_(z,Q).                    (ULR5)

At c_*=1 the residual branch is absent. Otherwise it is nonnegative,
normalized and even. The Gaussian branch is genuinely state independent
at the ORIGINAL exogenous Q; the latent transported variance theta is
not silently renamed Q. The measure nu_a(dQ) remains exactly unchanged.
Equation ULR5 is a positive decomposition used inside the compensator;
it does not alter a physical path or its future control.

## 4. Exact source-subtracted infinitesimal action in one observer

Fix the revealed small-clock fibre, a physical time and an observer age.
Let mu_i be the genuine incoming history measure for colour i, with
native normalized heights u_i(z)>=1. At the finite capped stage they
are bounded. A translation-invariant common Gaussian observation is

    K_C(y,z)=gamma_(2C)(y-Mz),
    a_i(y)=int K_C(y,z)F(u_i(z))dmu_i(z),
    F(u)=u^(-p), e=sqrt(a0a1), T_i=e/(2a_i), E=int e.   (ULR6)

A physical velocity mark w shifts the observer centre by D w, where
D=M E_v is independent of z. C may depend on the revealed future SMALL
clock. It is held fixed during the following large-mark operation.
Retain the same C throughout; no bQ mirror covariance is inserted.

For any actual endpoint row P define its population jump contribution

    X_P=sum_i int dy T_i(y)int mu_i(dz)int P_(z,Q)(dw)
          [F(u_i(z+w))K_C(y,z+w)-F(u_i(z))K_C(y,z)].     (ULR7)

Its EXACT signed native height mean in the base observer is

    D_P=sum_i int mu_i(dz) F'(u_i(z))K_C^*T_i(z)
                         int P_(z,Q)(dw)[u_i(z+w)-u_i(z)]. (ULR8)

Changing y to y+D w in the receiving term of ULR7 gives the identity

    X_P-D_P
      =sum_i int mu_i(dz)int dy K_C(y,z)int P_(z,Q)(dw)
         {F(u_i') [T_i(y+D w)-T_i(y)]
                        +T_i(y) D_F(u_i',u_i)},        (ULR9)
    D_F(u',u)=F(u')-F(u)-F'(u)(u'-u)>=0.

This is the full transformed-height curvature on this original jump,
with its exact original source and receiving height. It has not been
added to a second copy of the same curvature elsewhere.

For fully elementary differentiation one may work at the existing
finite common-carrier cap, where T_i and their reciprocals are bounded,
and at fixed positive lag. Then ULR7--9 are integrable on Q>L because
nu_a((L,infinity))<infinity and all capped heights are bounded.
The identity also holds for distinct incoming carriers whenever its
displayed terms are integrable. The finite common-carrier justification
does not assert a global bound on uncapped Hellinger first variations.

## 5. The common Gaussian branch has a nonnegative Renyi reserve

The exact scalar power inequality PH4 is

    F(u')[T'-T]+T D_F(u',u)
      >=(p+1)F(u)T^(p/(p+1))
                         [T'^(1/(p+1))-T^(1/(p+1))].  (ULR10)

For completeness, divide by F(u), put r=u'/u, and minimize
r^(-p)T'-(p+1)T+p r T over r>0. The minimizer is
r=(T'/T)^(1/(p+1)); restricting u,u'>=1 only increases the minimum.

Apply ULR10 inside ULR9 with P=G_Q. Because G_Q is independent of the
latent history, it can be taken outside the latent integral. The latter
becomes exactly a_i(y). This is the place where the common Gaussian
branch avoids the unequal-output-row obstruction.

Put eta=1/(p+1). The Hellinger identities

    a_i T_i=e/2,       T_0(y)T_1(y)=1/4

then give

    X_(G_Q)-D_(G_Q) >= N_Q >=0,                       (ULR11)
    N_Q=(p+1)int dy int G_Q(dw) e(y)
       {cosh[eta(log T_0(y+D w)-log T_0(y))]-1}.        (ULR12)

There is no comparison of posterior coefficient rows and no assumption
that mu_i has a Lebesgue density. The same common observation and
height source occur on both sides of ULR11. The first variations can
change arbitrarily along the receiver; that change is the reserve.

With the actual observed log odds ell=log(a1/a0), cosh x-1>=x^2/2
also proves the quantitative nonlocal velocity action

    N_Q>=1/[8(p+1)] int dy int G_Q(dw) e(y)
                              [ell(y+D w)-ell(y)]^2.  (ULR13)

By symmetry of G_Q it equivalently has the lower bound

    1/[16(p+1)] int dy int G_Q(dw) [e(y)+e(y+D w)]
                              [ell(y+D w)-ell(y)]^2.  (ULR14)

These are genuine finite-jump entropy reserves. They are not Gaussian
Fisher bounds and are not yet a spatial or full-phase communication
estimate.

## 6. Mixed original row, finite loss, and complete source accounting

Linearity of ULR7--8 in the endpoint row gives

    X_P-D_P=c_*[X_G-D_G]+(1-c_*)[X_R-D_R].             (ULR15)

The receiving part in ULR7 is nonnegative, so X_R>=-E. Also Euler
homogeneity and positivity of R_Q u_i give

    D_R=pE-p sum_i int [F(u_i)/u_i](R_Q u_i)K_C^*T_i dmu_i
       <=pE.

Therefore

    X_P-D_P >= c_*N_Q-(1-c_*)(p+1)E.                 (ULR16)

Integrating the unchanged original Q measure on Q>L yields

    int_(Q>L)(X_P-D_P)nu_a(dQ)
      >=c_*int_(Q>L)N_Q nu_a(dQ)-c_res E,
    c_res=(1-c_*)(p+1)(c_a/a)L^(-a).                 (ULR17)

One may retain N_Q only on a fixed finite subband if that is useful;
the rest is still handled with its exact signed mean and finite loss.
The latent residual R may depend on every original history label.
Neither its velocity symmetry nor its upper density bound is being
upgraded to source-receiver symmetry.

The large-mark mean D_P in ULR8 joins the small-mark signed mean from
the existing SDR rectangle. Together with the native physical height
derivative they equal the FULL original (P+L_actual)u_i, tested by
F'(u_i)K_C^*T_i. Thus the native inequality contributes the usual
relative physical loss c0 E, with an additional c_res E from ULR17.

The source is counted once: ULR9--12 spend the scalar curvature of the
Gaussian large branch in producing N_Q. There is no large-mark height
bridge, no B_ent for that same branch, and no additional retained copy
of its tested scalar curvature in this inequality. Small original
marks remain disjoint and retain their already proved actual bridge
Fisher/source/Bregman terms. A proposed combination with any other
large-mark source reserve must first split or rederive the action;
nonnegativity alone does not authorize double payment.

## 7. What is changed and what remains to prove

Compared with the finite revealed-jump organization, the same original
physical Gaussian branch now produces the explicit nonnegative action
ULR12. Its coefficient is structural, its Q-rate is original, and its
base observer is compatible with the full native signed mean. There
is no old large-mark Gaussian heat debit because no large physical
mark appears in the auxiliary observer.

The altered entropy experiment still requires a complete combined
small-clock rectangle and its ordered native scalar passage. ULR1--2
provide the large-clock compensator input, not that entire limiting
argument. The remaining substantive question is whether ULR12--14,
the kinetic transport and the retained small-clock source/Fisher action
force enough spatial communication to dominate the SAME coarse and
history terms. A finite-rate velocity action alone has not been claimed
to regularize arbitrary full-phase data or to prove the target theorem.
