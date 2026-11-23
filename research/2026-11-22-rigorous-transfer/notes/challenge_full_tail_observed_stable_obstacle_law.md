# A full-tail stable-obstacle law with finite observation intervals

Date: 22 November 2026. Author: `/root/proof_challenge`.
The exact stable-floor implementation was suggested by `/root/contact_envelope`.
Identifier: **SOCF35**. Status: **written finite-law construction and conditional native transfer; independent audit requested**.

This retains the entire stable tail already at every finite stage. It avoids invoking existence or uniqueness for an arbitrary rough infinite-activity state-dependent SDE: each auxiliary interval is an explicit constant-row Lévy process, and there are only finitely many possible rows. Decisions occur at discrete auxiliary observations, with honest continuous-time forced exits between them.

Dependencies: SOC35 `c24f9d92cdc55c8d19b2bd5baf468d1240afd47f` and audit `50f1bcb45bd5044ead2add25f1156beacc94dd7b`; the strict auxiliary-floor algebra SOCN35 `698c3cbeb485caee2143782ffca44becfa03c7fc`; SRT35 `b756d2890b876011ef75842faa8b3a5f87ac85bf` and audit `cbbd64ae094af90f7d1d480016b00a209a69b831`; CTS35 `a64ea57212d09783c5fa0f01cfb97ae128b88042` and audit `10e331e3cb04fbf34808cfa1fb18933e69283b77`.

## 1. Actual full-tail auxiliary rows

Fix

    0<c<lambda,
    0<eta_0<lambda-c,
    M=Lambda-c,
    eta_1=lambda-c-eta_0>0.                         (F1)

Choose finitely many disjoint symmetric Borel mark cells A_j within a finite annulus. They have finite stable mass. For each subset I of the cells, use the ACTUAL full row

    a_I(w)=eta_0+(M-eta_0) sum_(j in I) 1_(A_j)(w). (F2)

There are finitely many choices, all increment-even, with eta_0<=a_I<=M on EVERY mark. The corresponding velocity process is the sum of an exact isotropic eta_0-stable process and a finite compound Poisson excess process. In particular its far receivers have not been truncated.

At a fixed classical stage and on a fixed compact physical source region, the mark cells can be chosen so that

    0<=M^+_(eta_0,M) G-max_I L_(a_I)G<=epsilon_J.    (F3)

Indeed the full extremal operator is eta_0 L_1 G+(M-eta_0)P_G. Only its positive excess is approximated by the cells. The omitted small-mark excess costs the local C2 velocity bound times C r^(2-sigma); the omitted far excess costs C R_mark^(-sigma) because G is bounded. Partition the remaining annulus finely and use uniform continuity of the paired second differences on the finite classical receiving box. The maximum over all subsets is the sum of the positive cell averages. Its discrepancy from the integral of the positive part tends uniformly to zero. No regularity of the original row k is used.

The constant base eta_0 remains on both the omitted core and the omitted tail. F3 is an approximation of an extremal test on the original G; it does not erase any receiver of the actual auxiliary law.

## 2. Frozen domain, killed one-step kernel, and attained value

Freeze calendar time and position. Let 0<=G<=1 be the complete bounded original field. Take a bounded open live velocity set D inside a classical source/receiver neighborhood. Outside D a forced terminal receiver has the actual value G. For the native application below, D is a velocity ball intersected with an open high-feature region.

For an auxiliary observation length h>0 and a row a_I, let V^I be the explicit constant-row Lévy process and let tau_D^I be its first exit from D. Define, for bounded Borel F equal to G outside D,

    T_I F(v)=E_v[F(V^I_(h wedge tau_D^I))]
                         -q E_v[h wedge tau_D^I].     (F4)

The first exit is observed continuously, including a jump overshoot. These are the usual canonical killed Lévy kernels. They are Borel kernels on velocity; joint dependence on frozen calendar time and position is obtained by augmenting those coordinates as constant coordinates and killing on the corresponding open set. The usual completed canonical filtration is used. No smoothness of a receiving density or boundary is required in what follows.

Set S_0=G and iterate

    S_(n+1)=G outside D,
    S_(n+1)=max{G,max_I T_I S_n} inside D.             (F5)

Then G<=S_n<=S_(n+1)<=1. Monotone convergence gives a bounded Borel limit S with the same fixed-point equation. On {S>G}, select the first maximizing index I in a fixed enumeration. It is a Borel selector because the list is finite.

Run that row until the next observation time h or the forced D exit. At a surviving observation, stop if S=G; otherwise select a new row and repeat. A forced exit terminates immediately at its actual receiver. Let tau_aux be the total auxiliary duration, and let N be the number of performed intervals. At a continued observation source v, the fixed-point equality gives

    E[S(next)-S(v) | v]=q E[duration of this interval | v]. (F6)

Every interval except a final forced-exit interval lasts exactly h. Applying F6 up to n observations gives

    q E[elapsed auxiliary time]<=1-S(initial),
    E N<=1+(1-S(initial))/(qh).                     (F7)

For the second inequality first use the deterministic relation h(N-1)<=tau_aux on truncated histories. Therefore N is finite almost surely. Bounded convergence for terminal S and monotone convergence for elapsed time yield the exact attained gain

    E[G(receiver)-G(sender)]=W+q E tau_aux,
    W=S-G>=0.                                      (F8)

A sender with S=G selects the identity kernel. Every completed live receiver is an S=G contact. There is no unproved infinite-observation or infinite-activity controlled-law limit here: the stable component is explicit, the row list is finite, and the selected interval count is finite almost surely.

The auxiliary sampled-value chain also gives

    E[G(receiver)^2-G(sender)^2]
       >=W^2+E sum_intervals |S(next)-S(previous)|^2. (F9)

Indeed the exact conditional squared increment equals its sampled square plus 2q S(previous) times the conditional interval duration. All omitted terms are nonnegative. F9 pays sampled endpoint S increments. It does not by itself identify the full continuous-time auxiliary jump energy of S or G.

## 3. A buffered contact controls the full residual generator

Fix a compact set K of possible live contact sources with a positive distance b from the complement of D. At the fixed classical stage, G is C2 in velocity around D and its full L_(a_I)G is bounded there. Its modulus of continuity on the relevant compact is uniform over the finite row list; bounded far receiving values can be handled by the integrable-tail split.

At an S=G contact v, F5 and S>=G imply for every I

    E_v[G(V^I_(h wedge tau_D^I))-G(v)]
                         <=q E_v[h wedge tau_D^I]<=qh. (F10)

Write H_I=L_(a_I)G. Stopped Dynkin for the smooth original G gives the left side as E int_0^(h wedge tau_D^I) H_I(V_s^I) ds. If 0<delta<b, the constant-row stable maximal estimate gives

    |h^(-1) E int_0^(h wedge tau_D^I) H_I(V_s^I) ds-H_I(v)|
       <=omega_H(delta)+C_H C_(d,sigma) M h delta^(-sigma)
       =:epsilon_h(delta).                         (F11)

Here C_H bounds all H_I on D; on the event of displacement at most delta there is no exit and the modulus applies, while the complementary event bounds both the integral error and the lost duration. Fixed-stage uniformity is all that is needed. First choose delta small and then h small. Thus epsilon_h can be made arbitrarily small, uniformly over the buffered contacts.

Combining F3, F10 and F11,

    M P_G-eta_0 N_G<=q+epsilon_J+epsilon_h          (F12)

at every such contact. No differentiability of S, or limiting contact-set convergence as h goes to zero, is used.

## 4. Honest guards that supply this buffer

For a concrete finite physical construction choose a large fixed R, with the original field classical and its original source valid on a buffered phase box larger than |x|,|v|<2R. Fix 0<zeta<1/4. Physical evolution is allowed while

    |x|<R, |v|<R, G(t,x,v)>1-zeta/2.                (F13)

At a physical mesh time use the frozen auxiliary domain

    D(t,x)={v:|v|<2R, G(t,x,v)>1-zeta}.             (F14)

The auxiliary process is killed at its FIRST exit from F14. In particular it cannot traverse a low native feature and return invisibly. At an obstacle-contact completion, stop the entire law if F13 fails; otherwise resume physical evolution. An auxiliary continuation state outside the inner velocity guard may continue inside F14, but the original kinetic source is never applied there. Its path and its eventual receiver are retained in full.

Every live completed contact satisfies F13. At a fixed classical stage, uniform continuity of G and the gap zeta/2 supply a common velocity radius b>0 inside F14; the two velocity radii R and 2R supply the source-boundary buffer. This is exactly the buffer needed by F11. The physical source box and its receiving box are fixed before the mesh limit.

Between the finitely many deterministic PHYSICAL mesh times, run the exact c-stable kinetic reference. Stop on physical time completion or first exit from F13. Keep every actual exit receiver. Positive-age physical segments have densities, so an original a.e. source inequality can be applied there. The auxiliary calendar time and position remain frozen.

At a fixed stage, the same continuity/maximal-displacement argument as SOC transfers F12 from each completed contact along the next physical segment. Let epsilon_mesh be the resulting expected integrated excess. Then

    E int_physical [M P_G-eta_0 N_G-q]_+ dr
                    <=(epsilon_J+epsilon_h)T+epsilon_mesh=:epsilon. (F15)

There are finitely many physical resets. The existence and expected duration of each full-tail auxiliary excursion were proved in F7; no contact lies outside the declared source/feature guards while the physical source is used.

## 5. Original-field ledger and the actual operational law

Assume the exact original inequality

    (Y+L_k)G>=B-e,    B>=0,    lambda<=k<=Lambda.    (F16)

For the forward convention Y=partial_t+v.grad_x, physical evolution has dX=V dt. If the declared convention is partial_t-v.grad_x, replace V by -V when applying the operational estimates below; evenness and all row bounds are preserved.

With

    D_0=E[1-G(initial)],
    K=D_0+(e+q)T+epsilon,

the SOCN algebra and the exact gain F8 yield

    E[1-G(terminal)]
       +E int_physical (B+eta_1 N_G) dr
       +E sum_resets W+q E U_aux<=K.               (F17)

The full physical positive curvature, absolute material derivative and original generator action have exactly SOCN's bounds with this K and epsilon. The original-field squared chain plus F9 pays physical Gamma_c(G), obstacle-entry squares, and all sampled auxiliary S increments by at most 2K.

In particular the actual full operational duration is

    U_op=t_terminal+U_aux,
    E U_op<=2T+[D_0+eT+epsilon]/q.                  (F18)

Every auxiliary interval and every physical interval has a full increment-even stable row. On one common operational Poisson realization the row lies in

    lambda_op=min(c,eta_0)>0,
    Lambda_op=max(c,M)<infinity.                    (F19)

Physical time advances at rate one on physical pieces and zero on auxiliary pieces. Position evolves as V dt and has no reset jumps. Hence the literal law satisfies the operational hypotheses of CTS35, including during auxiliary excursions. There is no finite receiving-variance assertion: SRT35 applies to every nontrivial auxiliary excursion and forbids one.

The only partial auxiliary observation interval is a forced exit that TERMINATES the entire law. Every other performed auxiliary interval lasts h. Across all physical reset times, therefore,

    total number of performed auxiliary intervals<=U_aux/h+1. (F20)

This bound is independent of the number of physical resets and is useful for later fixed-annulus energy comparisons. Such a comparison is not included in F9 itself.

## 6. Maximal native tag and large-box exits

Before any auxiliary forced-feature exit the original G exceeds 1-zeta on the entire actual stable path. Physical paths exceed 1-zeta/2 before their own feature exit. Every terminal feature/inner-feature guard failure has deficit at least zeta/2. Thus F17 gives

    P(feature-related premature stop)<=2K/zeta.      (F21)

A large-box guard stop implies sup |V|>=R or sup |X|>=R. Take any fixed 0<p<sigma. The full stable maximal estimate SRT R8, applied to the complete operational law F19, gives

    E sup_(u<=U_op)|V_u-v_0|^p
                       <=C (E U_op)^(p/sigma).      (F22)

The actual exit jump is included. Because physical time is at most T,

    sup |X-x_0|<=T sup |V|.

For initial phases in a fixed bounded set, F18 bounded by a structural constant therefore implies

    P(large-box premature stop)<=C_Rate R^(-p),     (F23)

where C_Rate is structural and independent of the number of observations or resets, the native index, and R. Its parameters include the initial bound, T, p, and F19. This is a subcritical moment estimate, not a second-moment estimate.

Combining F21--23, all premature stopping before physical time T has probability at most

    2K/zeta+C_Rate R^(-p).                          (F24)

There is no additional unrecorded operational-clock cap or auxiliary-step cap. The expected duration has already made every excursion finite.

## 7. Parameter order and a concrete scalar meeting consequence

Suppose the native input has D_0=O(alpha) and e=A_R alpha+o(alpha) on each fixed R-box. Choose q->0 with alpha/q->0, and choose the annular approximation, h, classical stage, and physical mesh in the declared finite-stage order so epsilon=o(q). If a classical approximation error is present, include it in e and choose it o(q). Then

    K=O(q),    E U_op<=2T+o(1).

Fix the CTS clock bound C_*=2T+1 and its resulting half-space constant p_* using F19 and the bounded initial phases. These do not depend on R. Choose R sufficiently large that C_Rate R^(-p)<p_*/4. Fix a small zeta with disjoint native high-feature regions if two complementary fields are used. Finally choose the native and finite approximation parameters so 2K/zeta<p_*/4 and E U_op<=C_*.

CTS then gives each terminal half-space mass at least p_*/2 ON PHYSICAL COMPLETION, for each such law. In d=1, two independent laws starting at ordered positions have a probability at least (p_*/2)^2 of completed reversed terminal order, hence of a spatial path meeting at the same physical time.

Every radius and finite annulus used in this implication is selected before the native limit. If the original source constants depend on R, R is fixed before alpha, so A_R alpha/q still tends to zero. No source is evaluated outside its actual declared box.

This is a conditional native application of the proved finite construction: the actual native D_0/e inputs and all source/receiving buffers must be checked for the chosen fields. The resulting scalar spatial meeting still does not compare the two velocities there, establish occupation overlap, or prove the unrestricted target. A source-paid conversion from spatial path meeting to a common native phase observation remains the next mathematical obligation.


## 8. Linear running cost retains a fixed unscaled height on the full path

The preceding q much larger than alpha regime is not necessary for CTS. The following useful alternative was pointed out by `/root/contact_envelope`.

Suppose G=exp(-alpha F/2), F>=0, and on each fixed R-box

    D_0<=C_D alpha+o(alpha),
    e<=A_R alpha+o(alpha),

with C_D fixed. The original source coefficient A_R is finite; it need not be uniform as R grows. First apply CTS using the clock bound C_*=3T+2 and the fixed operational row bounds F19. This fixes p_* independently of R. Use F22 with C_* to choose R large enough that its large-box exit probability is below p_*/4. Only after fixing R, choose a constant

    a>=1+C_D+A_R,
    q=a alpha.

Choose the finite-stage errors epsilon=o(alpha). Then F18 gives

    E U_op<=2T+[C_D+A_R T+o(1)]/a<3T+2

for small alpha. This validates the clock bound used to choose R, without a circular dependence: enlarging the running-cost constant a does not change either operational row bound.

Now choose a fixed finite height H, and use

    zeta=1-exp(-alpha H/2)

in F13--14. Throughout every live AUXILIARY path the actual original height satisfies F<H. Every physical path satisfies the still stronger inner feature guard. For alpha H<=1, zeta>=alpha H/4, so the feature-stop bound is

    P(feature-related premature stop)
      <=8 [C_D+(A_R+a)T+o(1)]/H.                    (F25)

Choose H sufficiently large, after R and a, to make this less than p_*/4. Then choose alpha small and the classical/mark/observation/physical-mesh parameters so the displayed estimates hold. The velocity buffer in F11 may shrink with alpha through zeta; h is chosen after these fixed-stage quantities, so no uniform h lower bound is required.

Consequently the scalar completed spatial path meeting can be obtained while the ORIGINAL unscaled height stays below one fixed finite H on the full live operational paths, with the failure probability explicitly paid. The physical curvature and material budgets are now O(alpha), with constants depending on the fixed a,H,R. The full-tail auxiliary clock remains bounded rather than small.

This is a stronger interface for the native sharp-modulus geometry than a mere scaled G-tag statement. It does not make two different velocities at a spatial meeting identical, nor convert an ordinary-time receiving budget into a bound at a possibly singular meeting time. Those remain separate obligations.
