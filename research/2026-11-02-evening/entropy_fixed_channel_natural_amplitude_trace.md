# Fixed-channel layer cake pays the natural outgoing trace in an actual limit

Date: 2 November 2026 UTC. Author: `/root/entropy_gate`.
Status: complete auxiliary derivation; independent audit requested.
The simple final implication `e<=R` was pointed out by the root. No
narrow-wedge Young estimate is needed for it. The law is the ONE fixed
residual law of FCT; it is not silently identified with the original law.

Dependencies: FCT6 at `e9240dbe4cbc5eade82ad788474baa19c93cfbb6`,
BVC at `f9866cb6fa3267a1dc5cacfbf70ccd098d9c7f33`, and ISR at
`3657e4cd5157a508cff5c0d28e8197c9131e856d`. Actual-law compactness and
closure of the stable row bounds are the established repository
interfaces; the smoothing and alive-population limit needed here are
spelled out below.

## NCT1. Fix the receiver and the law before varying any observation scale

Choose a fixed upper velocity cutoff level R_max and a fixed stable
velocity-noise amplitude c sufficiently large that

`C R_max^2 c^(-2/sigma)<=1/2`,                     (NCT1)

with the constant from BVC6. Let `q=p_c` and choose one fixed eta>0
with `eta q<=lambda nu/2`. For every sharp parameter alpha, make the
single FCT change from P_alpha to Q_alpha that removes the first-channel
density `J=eta q`. The actual row under Q_alpha is K_alpha-J and keeps
the stable lower floor lambda/2. The original U_alpha and its clipped
field retain exactly the O(alpha) live-source payments of FCT7--9.

This same Q_alpha, q, eta, c and initial binary tag I are used for
EVERY h and a below. No additional law is selected as h changes.
Use a genuine velocity exit R<=R_max and let mu_alpha^R(t) be its
unnormalized surviving population.

For fixed B>0, first take the largest outgoing amplitude

`Y=X_t+hV_t+N_(B h^sigma)`, `Z=V_t+N_c`.

The full observation is equivalently

`(Y-hZ,Z)=(X_t+h G_x,V_t+G_v)`,
`G_x=N_B-N_c`, `G_v=N_c`,                           (NCT2)

with independent stable N_B,N_c. This is ONE fixed nondegenerate
reference pair of the type used by FCT. Its joint density is bounded
and continuous. Its receiver deficit

`d_alpha(t)=|F_alpha(t,X_t,V_t+N_c)-I|`

is independent of h as a random variable on the same enlarged space,
and FCT6 gives `integral E_Q d_alpha(t)dt<=C alpha`.

## NCT2. Transfer the strong budget to the outgoing observation

Write r_alpha^R(t,h,a) for the global unnormalized Bayes risk from
`X_t+hV_t+N_a` in the surviving population. As in GKO1, BVC6 and the
exact conditional-variance decomposition give

`r_alpha^R(t,h,B h^sigma)
 <=2 r_alpha,full^R(t,h)
 <=2 r_alpha,full(t,h)`.                           (NCT3)

The second inequality follows by using the original Q_alpha full
posterior as a trial estimator on the alive population. It does not
condition the row on survival.

At fixed t,h the hidden shear is unchanged as a varies, so adding
independent stable noise gives the genuine monotonicity

`sup_(0<a<=B h^sigma) r_alpha^R(t,h,a)
                    =r_alpha^R(t,h,B h^sigma)`.    (NCT4)

Combining NCT3 with FCT11 before Markov's inequality yields, for
`S0<=S<=1/alpha`,

`sup_(0<a<=B h^sigma) r_alpha^R(t,h,a)
 <=2 P_Q(d_alpha(t)>kappa alpha S)+C exp(-c0 S)`,
`h=exp(-S)`.                                      (NCT5)

Consequently exact layer cake proves the STRONG global budget

`integral_(S0)^(1/alpha) integral_0^T
      sup_(0<a<=B exp(-sigma S))
          r_alpha^R(t,exp(-S),a) dt dS <=C`.        (NCT6)

Constants depend on the fixed c, eta, B, R_max, T and structural data,
but not on alpha or the observation scale. This statement is stronger
than the pointwise C/S risk estimate. It is still not a uniform tail-
tightness assertion for the sharp family.

The natural amplitude

`L(h)=A h^(1+sigma)/(1+sigma)`, `0<A<=lambda/4`,

lies in this wedge for all sufficiently small fixed H. Thus NCT6
directly bounds its risk integral in `dt dh/h` on every legal sharp
window, including `h0=alpha^p` for fixed p>0.

## NCT3. The genuine alive population passes to one actual limit

Use the established tagged actual-law compactness for Q_alpha. Its
limit preserves the immutable initial I and the relaxed actual stable
row bounds, including the retained lower floor. No profile is declared
a martingale in the new law without FCT's already paid source.

One can select a genuine exit level R in a fixed interval below R_max
for which the alive record passes at almost every physical time.
Indeed, under the limiting path law, the measure obtained by integrating
the distribution of `sup_(u<=t)|V_u|` in t has only countably many
atoms in the level variable. Choose R outside them, and also outside
the atoms at any endpoint used. At times of path-evaluation continuity,
Skorokhod convergence gives convergence of the running maximum and hence
of the alive indicator away from the event that this maximum equals R.
The strict-exit convention changes only the exit time itself in the
ordinary-time occupation. Thus the tagged alive state laws converge
weakly for almost every t. Equivalently, one may keep the alive flag and
exit record in the joint compactness, verifying this same genuine-exit
identification. The prelimit estimates hold for all R<=R_max, so choosing
a good R after the path limit does not change q or Q_alpha.

For each fixed positive h,a, the two outgoing tagged densities are

`p_i^alpha(t,y)
 =integral 1_(alive,I=i) p_a(y-X-hV) dQ_alpha`.

The kernel is bounded and continuous. Weak tagged-alive convergence
therefore gives pointwise convergence in y, and the alive tagged masses
converge as well. The generalized Scheffe argument gives L1 convergence
of these nonnegative densities. Dominated convergence in t is valid
because their masses are at most one. Since the binary risk density
`p_0 p_1/(p_0+p_1)` is Lipschitz in the two nonnegative densities,

`integral_0^T r_alpha^R(t,h,a)dt
          ->integral_0^T r_*^R(t,h,a)dt`            (NCT7)

at every fixed h,a>0. The same proof works for the full two-channel
observation, if needed. No density of the unsmoothed law is assumed.

Apply NCT7 at the single largest amplitude `a=B h^sigma`, then Fatou
on each finite S interval and increase the interval. From NCT6 and
the exact fixed-h amplitude monotonicity,

`integral_(S0)^infinity integral_0^T
      sup_(0<a<=B exp(-sigma S))
          r_*^R(t,exp(-S),a) dt dS <=C`.           (NCT8)

This concerns ONE limiting actual law and ONE genuine alive population.
For it, the tail in NCT8 tends to zero. This is an iterated limit,
not a diagonal limit in the sharp parameter and the noise scale.

## NCT4. The natural amplitude band, energy and entire response are paid

At the same fixed hidden shear, define

`e_*^R(t,h)=r_*^R(t,h,L(h))-r_*^R(t,h,L(h)/2)`.

It is a genuine nonnegative amplitude debit and obeys

`0<=e_*^R<=r_*^R(t,h,L(h))`.                        (NCT9)

NCT8 immediately pays both `integral r_*^R dt dh/h` and
`integral e_*^R dt dh/h` at the NATURAL characteristic amplitude.
There is no need to absorb a narrow-wedge source or assume that the
band changes monotonically as h varies.

Let `K_*^Q` denote the ACTUAL residual row of the limiting Q law (the
finite channel J has already been removed). Let T_*^R be the entire
frozen old-posterior response of `K_*^Q-A nu` at this outgoing
observation. ISR1--5 apply
to the actual pre-exit hidden states and every receiving mark, including
marks that cause an exit. Since `h^sigma/L(h)=C/h`,

`|T_*^R(t,h)|
 <=C h^(-1) sqrt(r_*^R(t,h,L(h)) e_*^R(t,h))
 <=C h^(-1) r_*^R(t,h,L(h))`.                     (NCT10)

Hence

`integral_0^H integral_0^T |T_*^R(t,h)| dt dh<infinity`,
`lim_(H->0) integral_0^H integral_0^T |T_*^R|dt dh=0`. (NCT11)

The fixed-amplitude restart also gives
`L(h) D_Y,*^R(t,h,L(h))<=C e_*^R(t,h)`.
Therefore the normalized amplitude energy
`integral L(h)D_Y,*^R dt dh/h` and the physical projected vertical
energy `integral h^sigma D_Y,*^R dt dh` are finite with vanishing
H-tails. These are their exact weights; no additional factor `1/h`
for the physical energy is asserted.

The same bounds are uniformly finite on the legal prelimit windows,
by NCT6, but their prelimit H-tails need not be uniformly small.
All true killed-law sinks and endpoints remain in any dynamic identity.
The global risk-removal term is nonpositive; the information-removal
term has no fixed sign and must keep its actual perspective or its
mass-removal-segment formula at atoms.

## NCT5. What has changed and what has not

The scalar obstruction in CTC has a nonintegrable logarithmic risk.
The same-law, source-sensitive layer-cake estimate supplies a stronger
premise and excludes that scalar pattern for the actual limit described
here. This gives a direct same-receiver prelimit proof of the finite
natural outgoing response in the stated fixed-channel, fixed-genuine-
exit, iterated-limit scope. The limiting Dini property also follows from
older repository results, as reconciled precisely in NCT6 below; it is
not a first discovery of finite Dini information currents.

Absolute integrability is not a favorable sign or a contraction of the
directed information balance. This note also does not identify a full-
phase vertical debit with the outgoing one, transfer an arbitrary Borel
receiving representative to a singular pressure, or pay the EMD inverse
velocity-gap term. Removing the genuine exit and obtaining the required
dynamic sign/renormalization remain separate obligations. The original
unrestricted Hölder theorem is not claimed solved.

## NCT6. Reconciliation with the older actual-law Dini route

The following exact sources were fetched and read at publication
`74bc9364ed531f158dacfa3b0f5c2617a410b68a`:

- SCL, `../2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md`,
  `766c76142ace8a00585203303dc942847864ab49`, especially SCL2.1.
- LDB, `../2026-10-28-continuation/rank_log_transport_dini_label_blur.md`,
  `77bbb229a15e1a8fba87e97ccff2d449c7209c28`, especially LDB4.
- LDN, `../2026-10-28-continuation/rank_log_transport_dini_noise_extension.md`,
  `4edb8c5cea96a4e51bebc82d3a9669dc273392f8`, especially LDN2.
- BDC, `../2026-10-28-continuation/row_binary_dini_commutator.md`,
  `194f213fa829d6d1ce9edbb10fbb0aae07b642ec`, especially BDC1/3/5/6.
- BSD, `../2026-10-28-continuation/row_binary_shannon_dini_interface.md`,
  `ca96985393c1a2d8a17ab3f3d6b46e28175bf24c`, especially BSD1/5/6.

SCL2 gives an all-subcouplings logarithmic spatial-separation budget for
the weighted actual LSP limiting law. LDB and LDN turn it into finite
stable spatial-noise Dini risk. At any fixed genuine velocity exit R,
the unweighted alive occupation is dominated by a fixed constant times
the weighted occupation, so their conclusion applies to this actual
alive population. The same globally positive stable receiver p_c used
here has SCL's lower comparison on each fixed absolute receiving ball;
the constants may depend on c, but the fixed-law quantifiers agree.

There is a short additional transfer to the present outgoing observation.
For `|V|<=R`, stable bounded-shift comparability gives, uniformly in y,X,h,

`C_R^(-1) p_(B h^sigma)(y-X)
 <=p_(B h^sigma)(y-X-hV)
 <=C_R p_(B h^sigma)(y-X)`.

For example this follows from the uniform logarithmic gradient bound
after scaling by h. Each of the two colored densities has the same
comparison. The binary risk density `ab/(a+b)` is coordinatewise
increasing and homogeneous of degree one, so the ordinary spatial and
macro outgoing risks are comparable with the same fixed constant.
The natural outgoing risk is no larger than the macro outgoing one by
the exact fixed-shear amplitude monotonicity. Hence the older
SCL--LDB--LDN route already implies the limiting natural Dini input
used in NCT4. Conversely, NCT8 and this comparison give spatial Dini
risk directly in the present construction.

If spatial readability is needed, use that genuine independent spatial-
noise statement (or inherited LSP/OLU). Its zero-noise risk tends to
the conditional variance given X, by approximation of the bounded
optimal X-readout by continuous functions. Integrability in dh/h
forces that variance to vanish. One must NOT infer spatial readability
merely from the weak convergence of `X+hV+N_L` to X: at natural noise
scale, the vanishing hV channel can retain velocity information.

BDC already pays the binary coefficient commutator and microscopic
posterior energies for the natural triangular phase smoother from the
spatial Dini input. BSD already extends that payment to the corresponding
Shannon relative-entropy terms, with the actual stopping information.
Their exact remaining obstruction is the signed mixed-versus-revealed
boundary/communication issue in ARE, not the existence of one finite
Dini current. The new direct prelimit layer-cake formulation and its
explicit outgoing limit passage should be classified accordingly.
