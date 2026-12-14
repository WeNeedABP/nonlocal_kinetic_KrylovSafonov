# Stopped one-hot Moreau carriers: true killing price and native fine scale

Date: 24 November 2026 UTC. Author: /root/two_slot_reserve.
Identifier: **SKM38**.
Status: exact bounded-price and endpoint implications. The current hypothesis
in Sections 5--6 is explicitly conditional. No new selected stopped law,
relative-current estimate, or target regularity theorem is asserted.

## 1. Sources and the question being tested

The root proposed stopping the original two cohorts at a low native height,
then applying the bounded one-hot Moreau objective to the surviving tagged
measures. This note checks the actual receiving killing term and the precise
native fine-age arithmetic. The following complete sources were read:

* WCM38, `transfer_weighted_carrier_moreau_exact_current_and_law.md`,
  blob `907571e07a7901c9c772233e6f7481659d82c686`;
* VSL37, `potential_powered_cap_source_law_and_chain_birth.md`,
  blob `2e9f66627ea66e4c359768e9340fdaa44491b746`;
* FBO37, `potential_filtered_brier_overlap_complete_current_and_endpoints.md`,
  blob `166b2fe9a732d3364fcf53deaa3ccc0375588b5e`;
* JLD35, `communication_low_height_decision_improved_native_scale.md`,
  blob `10ec603e4bd4e66118188500458521dd586da1cd`;
* NCF35, `challenge_native_cap_uniform_gaussian_fine_face.md`,
  blob `6e9d78fadc0ca0422e358a267e57f2a5f27a593c`;
* KRD, `pure_tag_killing_and_singular_receiving_entropy_debit.md`,
  blob `892916e9a2e51b56a9d10b259626cd802ecf8f86`;
* BHK34, `challenge_birth_only_fixed_height_killing.md`,
  blob `12a99e9e49592da80ef95efef7a9c12ddb7b2327`.

WCM38 is in this window's `notes/`; VSL/FBO are in the 23 November
window, JLD/NCF in the 22 November window, KRD in the 9 November window,
and BHK in the 20 November window. First-height killing and its O(1/L)
mass budget already appear in BHK. The point added here is the bounded
Moreau price of the TRUE removed receiving measure and its exact use
with the inherited low-height fine face.

## 2. A stopped population on the original common physical law

Let each immutable cohort i enter the same original increment-even
physical law q at time t_i. Write its mass as m_i, with total M. Use
the original fields

    0<=f_i<=H, u_i=1-f_i/H, v_i=u_i^alpha, alpha>=2,

and the actual VSL constraint, with every receiving mark retained:

    A_q(1-v_i)<=F_H(t)-delta_v J_(v_i)-rho_v B_i,
    F_H=alpha epsilon_H+eta.                          (S1)

The original reference, the chosen row, and the process are the same
ones throughout this section. Let 1<L<H/2 and stop cohort i at

    T_i=inf{t>=t_i:f_i(t,Z_t)>=L}.

The stopping value is f_i(T_i,Z_(T_i)), including an actual jump
overshoot. No source-side replacement of that value is made. Suppose
the genuine entrance and finite-horizon ledger give

    H E_i[1-v_i(t_i)]+H int_(t_i)^T F_H(t)dt<=C_0.    (S2)

For an exact own anchor the first term vanishes. At a stopped path,

    1-v_i(T_i)>=1-u_i(T_i)=f_i(T_i)/H>=L/H.

Optional Dynkin for S1, retaining the nonnegative terminal deficit
and dropping only its nonnegative curvature/birth integrals, proves

    P_i(T_i<=T)<=C_0/L.                              (S3)

Thus the total actual killed mass is at most C_0 M/L. There is no
division by a conditional survival probability. If a separate spatial
exit is also killed, its probability needs its own ledger unless the
original exterior height plateau makes it part of this same first-height
event. No such additional exit estimate is assumed here.

Define the alive measures and the death measure by

    nu_i(t,dz)=m_i P_i(Z_t in dz, t<T_i),
    K_i(dt,dz)=m_i P_i(T_i in dt,Z_(T_i) in dz).

The exact weak law, away from the prescribed entrance atoms, is

    d nu_i=A_q^*nu_i dt-K_i.                          (S4)

In particular K_i is located at the TRUE RECEIVER of a killing jump.
For a test phi, optional Dynkin applied through T_i gives the full
original generator integral up to T_i, followed by subtraction of
phi(T_i,Z_(T_i)). This proves S4, first with ordinary localization
and then with the actual finite-stage integrability. Continuous
boundary killing is included in the same measure. The full generator
in S4 has not become a censored or normalized survivor generator.

The endpoint support is exact:

    supp nu_i(t) is contained in {f_i(t,.)<=L}.        (S5)

Using closed supports rather than the strict alive set only changes
the strict inequality to <=. An alive cohort can never retain a path
that previously crossed L and then returned.

## 3. The true killing price of the one-hot Moreau gap is bounded

Apply WCM's one-hot objective directly to the tagged measures
nu_0,nu_1. Put U=nu_0(1)+nu_1(1), 0<p<=1/4, m=2/p,
k>=1, c=(k+1)/k, and let Q and Z=Q-U be precisely WCM's variational
functional with these measures. This is a functional of actual stopped
cohorts, not the algebraic carrier v_i^2 mu of WCM's native-current
construction. A new optimizer law for this stopped functional has not
been constructed by changing that representation.

At a positive Gaussian band and positive color masses the canonical
insertion derivative is

    d_(nu_i) Z=h_i=Phi_i-1,
    0<=h_i<=C_k-1,  C_k=c(2+k)<=6k.                  (S6)

These bounds are WCM5--6; they hold at every phase, including phases
with no old tagged mass. Therefore at differentiability points the
literal killed current is

    dZ={sum_i int L_q Phi_i dnu_i+Copy}dt
                                      -sum_i int h_i dK_i.  (S7)

The observation/covariance derivative in Copy is counted once. The
transport part is included in the same moving kinetic coordinates
used for the observer; in arbitrary coordinates replace L_q by the
full source transport derivative. No native material term is present
in S7: the surviving tag target is the constant one-hot vector.
The native fields enter through the stopping rule and the feasibility
of the original row, not through a differentiated target amplitude.

In particular the unfavorable true killing contribution is bounded by

    0<=sum_i int h_i dK_i<=(C_k-1) K,
    K=sum_i K_i(dt,dz), K([t_0,T])<=C_0M/L.           (S8)

The same bound holds for atoms of the death measure, without assuming
a differential chain rule across a mass jump. Indeed the joint WCM
loss, after subtracting 1 per unit carrier mass, is nonnegative for
every source and output decision. Pointwise weighted Young gives

    p t^m f_i^(2-m)+(1-p)sum_j f_j^2
                     +k(1-t)^2 >= t^2+k(1-t)^2>=1/c.

Consequently Z is monotone under addition of positive tagged mass.
If nu'=nu-rho with rho>=0, testing the larger measure at the smaller
measure's optimum and using S6 gives

    0<=Z(nu)-Z(nu')<=(C_k-1)rho(1).                  (S9)

Approximation gives the same assertion when a color disappears. For
large L, S3 preserves both positive entrance masses on the relevant
band in any case. Thus S8 is valid as a measure bound, including
deterministic simultaneous deaths.

This is the precise difference from KRD's power-entropy diagnostic:
the old unbounded receiving Euler factor could amplify a tiny killed
mass arbitrarily. Here the actual receiving factor is bounded by O(k).
The location of K_i is nevertheless essential for S7; writing a source
mass loss in its place is still an incorrect current identity.

At any calendar time the alive measure is a submeasure of the same
original cohort continued without killing. S3 and S9 therefore also
show that their one-hot Moreau gaps differ by at most C k M/L.
Thus any already proved positive coarse gap on that original cohort
transfers when k/L is small. This comparison at a single time does
not relocate the receiving measure in the current identity S7.

## 4. The inherited native fine scale is exponential in L

The native logarithmic pair-height estimate used in FBO14 gives,
for opposite points in the supports S5,

    d_0(z_0,z_1)>=exp[-(2L+C_*)/b_*],
    b_*=c_phi/(2 log 2).                              (S10)

In particular this is not a lower bound of algebraic size L/H.
JLD6 gives its equivalent Euclidean form d_L>=c exp[-C(L+1)].

For the literal posterior of the stopped submeasures, the same
two-noise argument as FBO applies: each one-slot posterior marginal
is the Gaussian observation of nu_i, a submeasure of the genuine
cohort. The exponential noise-moment bound only uses the total mass.
Under FBO's declared revealed-observer covariance hypotheses, its
Brier overlap therefore obeys

    Fbar_car(t)<=C M exp[-c exp(-C_2 L)tau^(-1/sigma)],
    tau=T-t, C_2=2/b_*.                               (S11)

No active-label or gray replacement error occurs: the alive supports
really satisfy S5. Deterministic Gaussian versions can instead use
JLD6 and the literal covariance tail; their certified logarithmic
fine-age length is again of order L, with the declared log factors.

WCM18 and Jensen in the revealed observer give the actual Moreau
fine estimate

    Zbar(t)<=C M exp[-c p exp(-C_2 L)tau^(-1/sigma)].   (S12)

The factor p is retained. The constants in S11--12 must be those of
the chosen observer. Uniformity in a varying p,k requires a uniform
upper covariance/noise-moment bound, or an explicitly tracked
replacement c=c(p,k); it is not inferred from fixed-band continuity.

For example, to make the exponent in S12 equal to D>0, one may take

    tau_f=[c p exp(-C_2 L)/D]^sigma,                  (S13)

after a harmless structural reduction so this lies in the actual
observer band. The corresponding logarithmic age length is

    log(1/tau_f)=sigma C_2 L+sigma log[D/(cp)].        (S14)

Thus L=H/(log H)^r does not yield a polylogarithmic inverse age.
It gives an inverse age exponential in H/(log H)^r. NCF's other
all-scale algebraic fine face concerns powered features u^(beta H/p);
it is not a hard low-height support statement for these survivors.

## 5. What a fixed positive relative-current coefficient would give

Suppose, only as an additional premise on this SAME stopped-law
functional, that the complete continuous current and all remaining
paid terms satisfy

    dZbar>=-gamma Zbar/tau dt-(C_k-1)dK-dE,
    gamma>=0, E>=0.                                  (S15)

Here E includes every other actual unfavorable term; no such complete
comparison has been established in this note. Multiplication by
tau^(-gamma) and integration gives

    tau_0^(-gamma)Zbar(t_0)
      <=tau_f^(-gamma)Zbar(t_f)
        +(C_k-1)int_[t_0,t_f] tau^(-gamma)dK
        +int_[t_0,t_f] tau^(-gamma)dE.                (S16)

From the available mass budget alone one has only

    (C_k-1)int tau^(-gamma)dK
                    <=C k M tau_f^(-gamma)/L.        (S17)

For fixed gamma>0, S13 inserts the factor

    tau_f^(-gamma)=exp(sigma gamma C_2 L)
                                  [D/(cp)]^(sigma gamma).

There is no automatic L-to-infinity closure of S17. This is a
limitation of the AVAILABLE upper bounds, not a constructed late
killing process: among measures satisfying only K(total)<=C M/L,
concentrating that mass at t_f saturates S17. An additional time or
price correlation for the actual K could improve it. If gamma=0,
the killing price is simply O(k/L), which can vanish for fixed k.
For a fixed small positive gamma, favorable numerical constants
could also matter; no universal impossibility statement follows
from a divergent upper estimate.

In particular the proposal "fixed finite gamma, L=H/polylog(H)"
does not follow from the exact native low-height separation. It
requires a different separation theorem or a new weighted killing
estimate. Neither has been supplied by S3 or the old first-height
killing lemmas.

## 6. A vanishing relative coefficient would be sufficient

There is a useful conditional parameter window that the preceding
correction leaves open. Suppose along a family p,k,gamma one has

    k gamma ->0,  gamma |log p|->0,                  (S18)

and S11--12 have uniform constants. Choose, for gamma>0,

    L=sqrt(k/gamma), D=log(L/k).

Then L/k->infinity, gamma L->0, D->infinity, and at the fine age
S13,

    tau_f^(-gamma)
      =exp{sigma gamma[C_2 L+log D-log(cp)]}->1,
    tau_f^(-gamma)Zbar(t_f)<=C M(1+o(1))k/L->0,
    (C_k-1)int tau^(-gamma)dK<=C M(1+o(1))k/L->0.    (S19)

The elementary gamma log D term vanishes because gamma L->0 and
D<=L eventually. Take H afterward so H>2L and the original stage
defects satisfy S2. If E(total)=O(k/H) with the SAME uniform weight
bound, its term in S16 also vanishes. Thus a uniform positive coarse
gap, S15, S18, and these stated error bounds would contradict S16.
More generally any choice k<<L<<1/gamma works, with the mild log p
condition and D increasing slowly enough.

This is a conditional closing criterion, not a proof that gamma can
be made small. A current with merely finite gamma(p,k), the bounded
insertion price by itself, or the positivity representation of h_i
does not imply S18. In particular an infimum of positive Gaussian
potentials need not preserve the pointwise relative generator lower
bound of each fixed potential after the source decision is refitted.

The next mathematical obligation is now precise: derive S15 with
k gamma->0 on a newly constructed original-source-feasible stopped
law, or control the true weighted death term in S16 more strongly
than S17. The existing complete WCM current, the original full
source constraints, and the actual receiving deaths must all remain
in that derivation.
