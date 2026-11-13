# A spacetime birth classifier gives a constant moving-recent fine budget

Date: 2026-11-13 UTC. Author: /root.
Abbreviation: **STB**, version 2 (exact source-path correction only).
Status: auxiliary fine-face theorem and improved source-transfer budget;
independent audit requested. The signed heterogeneous current remains open.

The new ingredient is the sharp temporal extension already proved in STE.
The classifier uses spacetime level sets, and its error is charged at the
TRUE additive birth, before the marked velocity changes. Integration over
the horizon then removes the source-age density before the logarithmic
layer cake. No independence of a source count and a decoder error is used.

This is a specific new reason to revisit the moving-recent fine face.
MCS/ROT remain valid probability results. Their Poisson envelopes are not
needed for the family covered by the theorem below.

## 1. Same ordinary law, decoder, and actual mild source

Write sigma=2s and p=1+sigma. Keep NLA/GSR's actual conservative Student
natural law, all physical tails, its canonical small drift, genuine
original birth S, and immutable I. The original S is observed. The later
additive-source time is NOT observed.

For each S, let mu_c be the ordinary tagged law at elapsed age c.
Expectations below include the finite original birth measure in S and
the unchanged color masses. We use the same deterministic theta_alpha
as LFB/NLA and the ordinary linear fidelity input on a fixed strip:

    int_0^H E_mu_c |theta_alpha(S+c,X_c)-I| dc <= C alpha.       (STB1)

At a classical stage the right side may be C(alpha+e_j); those errors
are removed at each fixed alpha and fixed positive-floor family.
This note never transfers fidelity to a different fitted field.

For a genuine SAC additive channel with receiver Gamma_l, let
B_l(c)=K_l^*mu_c. The unchanged full continuation is denoted P.
Its actual seeded recent population is exactly

    nu_(l,h)(c)=e^(-c/h)mu_c
       +int_0^c k_h(a) B_l(c-a)P_(c-a,c) da,
    k_h(a)=h^(-1)e^(-a/h).                                    (STB2)

The seed is mu_0. Every receiving velocity and every subsequent
physical jump remain. Equation STB2 is the actual mild formula, not
a free-flight replacement.

For z>=z0 choose deterministic parameters

    tau_z=e^(-z),      0<l_z<=A,
    0<h_z<=C_h e^(-eta z),                                   (STB3)

where A,C_h<infinity and eta>0 are fixed. There is NO lower bound on
kappa_(l_z)h_z and NO lower bound on h_z. The functions l_z,h_z
need only be measurable for this fine-budget theorem.

At L in [L0,2L0], put c=L-tau_z and observe

    O=X_c+tau_z V_c+W_(tau_z)^copy,      physical time t=S+c.    (STB4)

The copy is the SAME independent TBC noise. The actual prior in STB4
is nu_(l_z,h_z)(c), and only (S,O), with the deterministic L,z, is
available to the predictor. In particular the current physical time
t is known; the later source time S+c-a is not.

## 2. Sharp spacetime modulus for the Student-averaged decoder

STE1 gives for the native normalized failure profile W_alpha

    |W_alpha(t,x,v)-W_alpha(s,y,v)|
          <=(1+C alpha) rho((t,x,v),(s,y,v))^alpha.

For delta=|t-s|+|x-y|<=1, the equal-velocity kinetic gauge obeys

    rho <= C (1+|v|)^(1/p) delta^(1/p).

The clipping/range map used by theta is 1-Lipschitz. Its fixed
Student receiver eta_0 has a finite positive moment. Consequently

    int (1+|v|)^(alpha/p) eta_0(v)dv <=1+C alpha               (STB5)

uniformly for sufficiently small alpha. To check the sharp constant,
differentiate this moment at zero and dominate by
log(1+|v|)(1+|v|)^(alpha_0/p), which is integrable for a fixed
sufficiently small alpha_0. Integrating STE therefore gives

    |theta_alpha(t,x)-theta_alpha(s,y)|
       <=(1+C alpha)(|t-s|+|x-y|)^(alpha/p), delta<=1.        (STB6)

Thus STE5's compact-receiver restriction can be removed for this
particular Student receiver without losing the 1+O(alpha) constant.
Only the SAME native profile and its established temporal extension
are used. The classical residual source adds its already vanishing
fixed-strip error before the native passage.

## 3. A measurable classifier using spacetime level sets

Fix 0<gamma<min(1,eta), and then choose a small structural b0>0.
For z0 large enough and alpha z<=c_f with c_f>0 small enough, STB6
implies separation by at least exp(-gamma z) of the two spacetime sets

    A_(0,z)={(t,x):theta_alpha(t,x)<=b0 alpha z},
    A_(1,z)={(t,x):theta_alpha(t,x)>=1-b0 alpha z}.            (STB7)

Both sets are taken in one fixed enlarged time strip containing
all birth and current times used below. Distances use
|dt|+|dx|. For points at distance at most one this follows from
STB6; larger distances are harmless.

For example, on a fixed small range of u=alpha z,
exp(-gamma u/p)<=1-(gamma/(2p))u.
The factor C alpha is absorbed by increasing z0. Taking b0 much
smaller than gamma/p then makes the high-low gap incompatible
with a distance below exp(-gamma z). All constants are independent
of alpha.

Let J_z(t,o) be the label of the nearer set in STB7, with any fixed
tie rule. The level sets are closed in their time strip, so this is
a Borel classifier. Empty-set cases are assigned consistently; a
good parent of color i itself makes A_(i,z) nonempty.

If a parent birth point (s,x) satisfies
|theta_alpha(s,x)-I|<=b0 alpha z and

    |t-s|+|o-x| <= (1/4)exp(-gamma z),                       (STB8)

then J_z(t,o)=I. The classifier does not receive s or x; these are
used only to prove that its actual observation is close to one
of the two deterministic level sets.

## 4. A small actual path moment after the additive birth

Choose 0<beta<min(1,sigma). For the Student natural row, the canonical
small drift and small quadratic-variation density are bounded.
Its complete large-mark rate is bounded, and

    int_(|w|>1)|w|^beta Q(v,w)nu(dw)
                           <=C(1+|v|^beta).                (STB9)

For completeness, when |v| is large, split |w|<=|v|/2 and its
complement. On the first part the Student ratio is bounded and
beta<sigma integrates the original large tail. On the complement,
|w|^(-d-sigma)<=C<v>^(-d-sigma); the incoming Student factor cancels
this power. The remaining receiver moment is finite for beta<sigma.
Bounded v is immediate. No mark is deleted.

The compensated small martingale has bounded expected maximal
beta moment on a fixed horizon by its square bracket. For beta<=1,
the beta power of the sum of the large jump magnitudes is at most
the sum of their beta powers. Compensation, STB9, and Gronwall give

    E_(s,x,v) sup_(0<=r<=H)|V_(s+r)|^beta
                               <=C_H(1+|v|^beta).          (STB10)

This uses the supplied actual natural law. It does not presume
uniqueness for arbitrary measurable rows.

At an additive birth, V_start=V_parent+lY with Y~Gamma.
The ordinary parent beta moment and the fixed Gamma beta moment
are finite. For l<=A, STB10 is therefore uniformly integrable
after averaging the parent population.

Consider a true source term of age a in STB2, and its parent
position X_(c-a), before the additive mark. Since actual X'=V,

    |X_c-X_(c-a)| <= a sup_(c-a<=r<=c)|V_r|.

The time difference is exactly a, and the observed displacement
also contains tau V_c and the independent TBC copy. Using
beta<=1, STB10, and the TBC beta moment yields, after integrating
the finite horizon range,

    E[(a+|O-X_(c-a)|)^beta]
              <=C_A (a^beta+tau^beta),                    (STB11)

with the source/horizon integrals understood as in Section 5.
For a single conditional start the right side has the harmless
factor 1+|V_parent|^beta before averaging. The copy term
tau^(beta(1+1/sigma)) is smaller than tau^beta for tau<=1.

Averaging a against k_h gives C_A(h^beta+tau^beta).
Markov's inequality at STB8 thus bounds the integrated
bad-displacement term by

    C_A exp(gamma beta z)(h_z^beta+tau_z^beta).             (STB12)

By STB3 and gamma<min(eta,1), its integral over z>=z0 is finite,
uniformly in the whole chosen parameter family. In particular,
making h smaller cannot worsen this estimate.

## 5. Integrate the true birth time before the layer cake

For the source part of STB2, STB7--8 bound the classifier error
by the bad displacement already paid and by

    int_(L0)^(2L0) int_0^(L-tau_z) k_(h_z)(a)
       E_mu_(L-tau_z-a)
        1_{|theta_alpha(S+L-tau_z-a,X)-I|>b0 alpha z}
                                  da dL.                 (STB13)

The additive receiver does not alter the parent X, time, or tag.
The complete later continuation preserves mass. Therefore no
extra receiver or future factor is attached to this bad-parent
indicator.

For each FIXED z, set r=L-tau_z-a. Enlarge the resulting r range
to [0,2L0] and the a range to [0,infinity). Since the integrand
is nonnegative and int k_(h_z)=1, STB13 is at most

    int_0^(2L0) E_mu_r
       1_{|theta_alpha(S+r,X)-I|>b0 alpha z} dr.           (STB14)

This is the essential order of integration. The source age may
depend on z arbitrarily; it has disappeared from STB14 before
integrating z.

Now ordinary layer cake gives

    int_(z0)^M STB14 dz
       <=(b0 alpha)^(-1)int_0^(2L0)
                      E_mu_r|theta_alpha(S+r,X)-I|dr
       <=C.                                              (STB15)

The seed term in STB2 is treated with the SAME spacetime
classifier using its current ordinary point (S+c,X_c).
Drop its factor e^(-c/h)<=1. Its bad-parent layer cake is again
STB15, and its displacement is only tau V plus the copy, already
summable. No seed identification with K_l^*mu_0 is made.

Since the unrestricted binary Brier risk is no larger than the
loss of the particular classifier J_z, we have proved

    BOX: int_(z0)^M int_(L0)^(2L0)
         B^I_(nu_(l_z,h_z)(L-e^-z),H_(e^-z)) dL dz <= C,
         z0<=M<=c_f/alpha.                                (STB16)

C depends on the fixed A,C_h,eta and structural strip parameters,
not on the minimum h_z, on kappa_l h_z, or on M,alpha.

All source times remained latent. There is no use of a Poisson
scale independence, a pathwise count envelope, or a comparison
of separately fitted posteriors. The actual mild law is used
throughout.

## 6. Native order and SAME-field fine transfer

At each alpha first fix the entire deterministic parameter family
on a finite z interval and a positive copy floor. True exits and
classical/smoothing errors are removed in the original order.
The raw parent error in STB15 is then C(alpha+e_j)/alpha, with
e_j removed at fixed alpha. Any finite-parameter source/exit
error is removed at that same stage. This theorem asserts no
uniform j(alpha) rate and no optional selection of a floor.

PCB21 and SAC19 give, for every fixed l,h, the integrated
SAME-field recent fidelity of F and U, uniformly in both parameters.
At each fixed z, the L-to-c change is legitimate and gives

    int_L E_nu_(l_z,h_z)|F-I| + E_nu_(l_z,h_z)|U-I| dL
                                                        <=C d_j.

True bounded-field variance differs from binary Brier risk by
at most twice the corresponding absolute field error. Hence
STB16 transfers to either SAME field with an extra C d_j M.
It is bounded on M<=c_f/alpha and vanishes if alpha M tends
to zero after the native passage. This is a fine-face assertion;
no arbitrary current or rough-clock product is inferred.

## 7. Consequence for the RMC signed-potential budget

The fine theorem allows, on ONE moving family, the choice

    z=log(tau_*/tau),  h(tau)=epsilon tau/(1+z),
    l(tau)<=A,  0<epsilon<=1,                              (STB17)

with a CONSTANT fine budget independent of epsilon.
A fixed offset tau_* only changes structural constants in
STB3--16.

RMC's exact comparison to the instantaneous additive birth has
on the fine physical strip

    |E(tau)|<=C epsilon/(1+z)+C exp[-c(1+z)/epsilon].

The coarse seed is kept as in RMC: E at the genuine first birth
is nonpositive, and its compact-coarse integral is O(epsilon).
For coefficient-one Gamma and a remaining nonnegative scalar
clock with integral at most K, the exact integration-by-parts
payment of the BARE signed dE is therefore at most

    C exp(K) epsilon [1+K+log(1+M)]                       (STB18)

up to the exponentially small fine seed. This keeps the
logarithmic debt identified in RMC; it does not pretend that
weighted endpoint smallness alone pays it.

Now take epsilon=M^(-q) with ANY fixed q>0. The potential cost
vanishes, while STB16 stays constant. The corresponding
already-identified instantaneous native work satisfies

    int G(z) C alpha/h(tau) d tau
                          <=C alpha M^3/epsilon
                           =C alpha M^(3+q).              (STB19)

Thus M=alpha^(-r), 0<r<1/(3+q), pays those terms and preserves
the divergent coefficient-one reciprocal integral. The SAME
fine-field correction alpha M vanishes too.

This removes ROT/RMC's earlier fine-budget penalty for shrinking
epsilon. RMC's deterministic-floor construction remains valid,
but is no longer required merely to pay this particular
signed-potential error when STB's spacetime decoder is available.

Nothing in STB proves the missing current estimate. The
instantaneous additive-birth parent row and its fresh-velocity
dilation remain exactly as in RMC9. For the instantaneous
logarithmic mixture, the upper boundary isolated by LKB remains.
For USL, the full rate-weighted source commutator remains.
STB does not cover an arbitrary outer mixture containing source
ages that stay macroscopic as z tends to infinity.

## Exact source bindings

- STE: research/legacy-root/notes/2026-10-27a/sharp_temporal_extension_of_same_time_profiles_20261027a.md,
  a1de247bcedcfc1a67087f94cacc7252ab3a76b2, especially STE1 and STE5.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
- LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe.
- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df.
- PCB v1 baf9ee27beb960309a751597b31b319747d9d51a.
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- RMC v1 762bf747fe17cc3616d92d77489f8cb7b2b9f32b and its audit
  51fa281c733e0d6c85c4278628f305076313fd9e.

Provenance: /root identified the sharp spacetime birth classifier
and the horizon-to-birth-time integration. /root/current_bound
independently reconstructed its Student temporal constant,
actual path moment, latent-time classifier, and layer cake.
A separate frozen-source audit is still required.
The exact original target remains unresolved.
