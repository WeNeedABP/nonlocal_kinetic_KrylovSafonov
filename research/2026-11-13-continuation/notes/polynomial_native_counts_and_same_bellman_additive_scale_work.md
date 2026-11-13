# Polynomial native counts pay the same Bellman field at all additive scales

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: PCB. Version 1, frozen candidate; independent audit requested.
Scope: one unchanged natural baseline, one fixed Bellman sequence and
limit, and actual small additive channels at arbitrary scales. Linear
native bounds are uniform in their growing rates and in source age.
No source-current sign or communication theorem is asserted.

## PCB1. Fixed field, actual channels, and exact inputs

Use NGB v2 (2c07b3240b5265ba83bfe59e03f373e114d57ef8; audit
8ac242d53d00185ba2b939a3b97983435263110b), with NLA v2
(a0b78dd9cf86ae5c47327a3028c7754b878fd8e9), its original product-born
family, observed birth S, immutable binary I, smooth q_s, and g=epsilon r.

Let V_n be its CLASSICAL annular Bellman values, J_n their nonnegative
Hamiltonian densities, U the SAME natural baseline linear value, and
F=lim V_n their locally uniform limit. Write

    A(t)=int_t^H a(s)ds,
    Y=int_S^H a(t)theta_tilde_j(t,X_t)dt,
    G_n(t,z,I)=V_n(t,z)-A(t)I,
    d_j=C(alpha+e_j+e_theta).

The control margin is the fixed NGB margin, independent of all channels
below. Controls are tag-blind, original-even and within that margin.
At each Bellman cutoff an optimal feedback exists by NGB's classical
verification. Controls may be switched at a stopping time determined
by the marked history; this is an allowed predictable control and does
not reveal or depend on I.

SAC v1 (8cb7aba2f85ab5f2476d59afb802e22eeabde1df) constructs a common
reserved original-even channel

    C_l(v,w)=kappa_l Gamma_l(w)g(v)
                      [1/g(v+w)+1/g(v-w)],
    kappa_l=c_* l^(-sigma),       0<l<=1,

with Gamma_l the full-tail scaled density proportional to
l^(-d)<w/l>^(-2(d+sigma)). Its total original and natural intensities
are <=C kappa_l, uniformly over every allowed control. The first
natural branch is exactly the constant-rate additive channel
kappa_l Gamma_l(w)dw. The other branch remains in the physical law.

This reservation is valid simultaneously with the old product source
by allocating fixed fractions of the lower core. For each l it is a
designation of existing physical marks, not a law change. A common
constant-rate marked branch exists for every controlled law used in
the splice below. All full receivers, companion marks, canonical
drifts, and original exits remain.

Denote the entire even-channel count by M_l and the retained natural
additive count by N_l. Thus N_l<=M_l on the natural marked space.
We first take kappa_l>=1; the remaining fixed structural range is
handled by replacing kappa_l with 1+kappa_l and changing constants.

The polynomial native induction below uses CWF
(41e902b8db9f8a77f6255e2abbb16c97e4156c9e), CPB's sharp overshoot,
and NGB1's UNIFORM controlled folded/gray package. It does not use
an exponential-count likelihood with a rate-dependent constant.

## PCB2. Polynomial count-weighted native fold induction

Fix an integer p>=0 and put

    Z_p(t)=(1+M_l(t)/kappa_l)^p.

The source count has intensity <=C kappa_l, so for every fixed q,

    sup_controls E sup_(t<=H) Z_p(t)^q <=C_(p,q).          (PCB1)

At a selected even-channel jump,

    0<=Delta Z_p
       <=(C_p/kappa_l) Z_(p-1)(t-),      p>=1.             (PCB2)

Let f=clip W, H_W=min(W,1-W), and G_f=|f-I|. The channel's even
pairing is exact:

    int C_l(v,w)G_f(v+w)dw
       =a_l(v)G_f(v)+(1-2I)L_(C_l)f(v)
       <=C kappa_l G_f(v)+C A_f(v).                       (PCB3)

Consequently the extra receiving term in the product Z_p H_W is
bounded above by

    C_p Z_(p-1) G_f
             +(C_p/kappa_l)Z_(p-1) A_f.                  (PCB4)

The induction begins at p=0 with the original controlled native
folded, clipping, live, and receiver estimates. Suppose these
estimates hold with weight Z_(p-1). PCB4 then has integrated
expectation <=C_p(alpha+e_j). The deterministic folded forcing
times Z_p is bounded by PCB1. At the terminal stopped state the
negative contribution is bounded by Z_p O_j, and

    E[Z_p O_j]
       <=(E Z_p^2)^(1/2)(E O_j^2)^(1/2)
       <=C_p(alpha+e_j).

Here the actual CPB overshoot has L2 size O(alpha); a square-root
native loss is not substituted. Thus the folded product pays
E int Z_p dK and hence the weighted raw curvature and drift.

Next multiply the two convex clipping decompositions by Z_p.
Their extra receiving terms are nonnegative and have the same
favorable sign as CWF9. The terminal clipping values are at most
O_j. This pays their weighted compensators and therefore

    E int_0^tau Z_p A_f dt
        +E int Z_p d|B_f| <=C_p(alpha+e_j).                (PCB5)

Finally the affine binary-error product with Z_p has the receiving
term PCB4, and its drift is paid by PCB5. Hence

    sup_(t<=H)E[Z_p(t cap tau)G_f(t cap tau)]
                                      <=C_p(alpha+e_j).   (PCB6)

This completes the induction. The same fixed product-channel
pairing, multiplied by Z_p, pays its true receiving deficit.

All products are first localized in count and compensators.
The receiver majorants above and the sharp terminal estimate
justify Fatou/dominated passage with the displayed signs.

At gray exit the terminal folded height is at least 1/4, modulo
the same negative overshoot. Thus E[Z_p(tau)1_gray]<=C_p(alpha+e_j).
Conditional future polynomial count moments satisfy

    E[Z_p(H)|F_tau]<=C_p Z_p(tau),

by the bounded count intensity and kappa_l>=1. Gray continuation
therefore has the same linear cost. The original box continuation
is o_j by PCB1 and its true exit probability. Exiting marked
receivers are included throughout.

The native natural endpoint-g argument now gives, uniformly over
EVERY allowed control and every l,

    E^(g,b) int_S^H
       (1+N_l(t)/kappa_l)^p |theta_j(t,X_t)-I|dt
                                      <=C_p(alpha+e_j).   (PCB7)

Its first-source normalization and original birth coordinate are
unchanged. As in NGB, the controls begin only after that first birth.
No pointwise assertion on an individually conditioned birth fiber
is made.

## PCB3. A uniform polynomial FINAL-count reward input

The retained natural branch has deterministic rate kappa_l under
every allowed control. Conditional count moments consequently obey

    E[(1+N_l(H)/kappa_l)^p|F_t]
                       <=C_p(1+N_l(t)/kappa_l)^p.         (PCB8)

Binary affinity gives the exact identity
|Y-I|=int a(t)|theta_tilde_j(t,X_t)-I|dt.
Combining PCB7--8, including the bounded smoothing error, yields

    sup_controls E[(1+N_l(H)/kappa_l)^p |Y-I|]
                                               <=C_p d_j. (PCB9)

Only a FIXED polynomial degree is used below; p=2 suffices.
The controlled class includes the feedback splices at individual
marked event times. This matters: PCB9 is not merely a statement
on the unchanged baseline.

## PCB4. Tag-blind splicing at the k-th actual additive event

Let R_k be the k-th retained additive event after S, and keep its
ACTUAL postjump state. Denote the unchanged natural baseline by Q.

For color zero, switch from baseline to the optimal V_n feedback
immediately AFTER R_k. This policy is tag-blind: it makes the same
switch for both colors. Until R_k its law agrees with Q. Classical
verification and the nonnegative Bellman penalty give

    V_n(R_k,Z_Rk)
       <=E_opt,future int_Rk^H a(t)theta_tilde_j(t,X_t)dt.

For color one, the zero-control baseline is admissible, so V_n>=U
and

    A(R_k)-V_n(R_k,Z_Rk)
       <=E_base,future int_Rk^H a(t)
                                  [1-theta_tilde_j(t,X_t)]dt.

These are two separate admissible comparison policies, neither
chosen using the hidden tag. Restricting their expectations to
I=0 or I=1 does not make the policy tag-dependent.

On {R_k<=H}, every continued controlled law has N_l(H)>=k.
Apply PCB9 to each splice, with the full reward error dominating
its future restriction. It follows that

    E_Q[1_(R_k<=H)|V_n(R_k,Z_Rk)-A(R_k)I|]
       <=C_p d_j min{1,(kappa_l/k)^p}.                    (PCB10)

The minimum is proved BEFORE summing event indices. Since p>1,

    sum_(k>=1) min{1,(kappa_l/k)^p} <=C_p kappa_l.

Therefore the SAME baseline field has the literal receiver bound

    (1/kappa_l) E_Q sum_(R_k<=H)
         |V_n(R_k,Z_Rk)-A(R_k)I| <=C d_j,                 (PCB11)

uniformly in l AND in the Bellman cutoffs n.

The same splicing proof at a deterministic time, or at a tag-blind
stopping time, with the measurable prefix weight bounded by the final
count, gives

    E_Q[(1+N_l(T)/kappa_l)^p
             |V_n(T,Z_T)-A(T)I|] <=C_p d_j.               (PCB12)

This statement uses the remaining reward mass A(T), not I after
reward has begun. Before T1, A(T)=1.

## PCB5. Counted Hamiltonian work without an exponential likelihood

On the baseline, at each classical cutoff,

    dG_n=dM_n-J_n dt-a(t)(theta_tilde_j-I)dt,
    G_n(H)=0.

The product N_l G_n has selected source term equal to the TRUE
receiving G_n dN_l. Hence

    E int_S^H N_l(t)J_n(t,Z_t)dt
      =E sum_(R_k<=H)G_n(R_k,Z_Rk,I)
         -E int_S^H N_l(t)a(t)(theta_tilde_j-I)dt.          (PCB13)

PCB11 and PCB9 pay its right side in absolute value. Thus

    E int (N_l/kappa_l)J_n dt <=C d_j.                    (PCB14)

The unweighted work is <=C d_j: Dynkin gives
E int J_n=E V_n(S)-E Y, and the same admissible-control comparisons
bound the initial value and reward errors linearly. One may retain
NGB's harmless vanishing cutoff error here without changing any
limit below.

Because N_l has deterministic rate,

    E[N_l(H)|F_t]=N_l(t)+kappa_l(H-t).

Tonelli now gives the FINAL-count work bound

    E[(1+N_l(H)/kappa_l) int_S^H J_n dt]
                                                    <=C d_j. (PCB15)

No likelihood moment of order exp(C kappa_l H) appears.

The Hamiltonian lower bound
J_n >=c int_(annulus_n)|D_gV_n|nu-C epsilon_n,
combined with PCB15 and the uniform normalized count moments, yields

    E[(1+N_l(H)/kappa_l)
          int_S^H int_(annulus_n)|D_gV_n|nu dt]
                                         <=C(d_j+epsilon_n). (PCB16)

Passing locally uniformly in V_n and then by full-mark Fatou, on
the SAME baseline and SAME marked count for each fixed l, gives

    E[(1+N_l(H)/kappa_l)
          int_S^H int|D_gF|nu dt] <=C d_j.                 (PCB17)

The constant is uniform in l. This is the exact ground-state
centered curvature, not a newly asserted full ordinary A_F.

## PCB6. Full actual bracket with the same normalized final count

The full square of G_n uses the actual natural jump energy:

    d(G_n^2)
      =dM_n^square+
          [Gamma_Q V_n-2G_n J_n
                    -2G_n a(theta_tilde_j-I)]dt.

Multiply by N_l. The selected receiving-square term is nonnegative.
Since G_n(H)=0 and |G_n|<=1,

    E int N_l Gamma_Q V_n dt
      <=2E int N_l J_n dt
          +2E int N_l a|theta_tilde_j-I|dt
      <=C kappa_l d_j.                                  (PCB18)

Together with the unweighted bracket and the same conditional
future-count identity this proves

    E[(1+N_l(H)/kappa_l)
                     int_S^H Gamma_Q V_n dt] <=C d_j.     (PCB19)

The full row, including every companion mark and large receiver,
is used. Local-uniform convergence and Fatou pass PCB19 to F.

Localization in PCB13 and PCB18 is legitimate: all cutoff fields
are bounded, the normalized count moments are uniform, the receiving
absolute error is PCB11, and the native reward count is PCB9.
There is no missing receiving square at an additive event.

## PCB7. Uniform source-age Bellman fidelity and literal receivers

At the classical stage,

    0<=V_n-U=E_Q,future int J_n.

For SAC's seeded actual recent weight L_(l,h), integrating the
exponential age kernel before the count gives

    E int L_(l,h)(V_n-U)dt
       <=E[h+N_l(H)/kappa_l] int J_n dt
       <=C d_j,       0<h<=1.                             (PCB20)

SAC's harmonic calibration and local-uniform/Fatou passage yield

    E int_pre-reward L_(l,h)|F-I|dt <=C d_j               (PCB21)

uniformly in l,h. The limiting literal receiver version of PCB11
also holds by bounded convergence over the finite actual count:

    (1/kappa_l)E sum_(R_k<=H)|F(R_k,Z_Rk)-A(R_k)I|
                                                   <=C d_j. (PCB22)

The entire future is the unchanged physical law. No later source
timestamp is exposed to the observation.

## PCB8. The same limiting kinetic variation has normalized count work

Use NKT v1 (67572740022fb34a27c07e033f4f4d6797876b72) for the SAME
limiting field and baseline. Write its continuous predictable increasing
compensator as K^F, to distinguish it from the remaining reward mass A.
Then

    d(F-A I)=dM-dK^F-a(theta_tilde_j-I)dt.

The product with N_l, terminal value zero, and PCB22 imply

    E int N_l(t)dK^F_t <=C kappa_l d_j.                   (PCB23)

One may first localize N_l and K^F; PCB12 passes to the limiting field
and pays the stopped terminal error. Bounded convergence at H and
Fatou for the nonnegative compensator remove the localization.

Optional projection of the terminal count against the continuous
predictable measure dK^F gives

    E[N_l(H)K^F_H]
      =E int [N_l(t)+kappa_l(H-t)]dK^F_t
      <=C kappa_l d_j.                                  (PCB24)

This identity can be justified first for bounded compensator levels
using its level hitting stopping times, then by monotone convergence.
It is not a replacement of a final count by a predictable count
inside an unverified drift calculation.

NKT identifies the continuous kinetic remainder before reward as

    B_kin=-K^F-int L_QF dt,
    |L_QF|<=C int|D_gF|nu.

PCB17 and PCB24 therefore prove

    E[(1+N_l(H)/kappa_l) TV_pre-reward(B_kin)]
                                                  <=C d_j. (PCB25)

In particular the actual recent instantaneous field work has the
explicit bound C d_j/h. The same bound applies to its full jump
energy and paired-generator work through PCB17--19.

## PCB9. Meaning for the critical source-age regime

At kappa_l h comparable to one, h is comparable to l^sigma.
PCB17--25 now supply the SAME Bellman field, its exact D_g curvature,
full actual jump square, literal additive receivers, and kinetic
variation, all with linear normalized native input. These estimates
are uniform as l decreases; their proof used fixed-degree polynomial
counts and tag-blind stopping-time splices, not exponential likelihood
constants.

They do NOT make the instantaneous recent work uniform in h:
its available bound is still C d_j/h. Nor do they transfer the
instantaneous additive-birth posterior scores to positive-age
descendants. SMD (f06df238881bcb874ec340cc80349b9866f0b083) records
the extra scale-dilation boundary that also remains in a log mixture.

A closing argument must still exploit the exact signed source and
full physical square at this transition. The new work is a
same-field, same-law uniform native interface for that test, not
its unresolved sign.
