# A full-phase Student alternative to the remaining current criterion

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: conditional closing criterion and exact observation interfaces;
independent audit requested. The signed current premise is NOT proved.
This uses lower semicontinuity, not an entropy-diagonal equality for
correlated Student coordinates.

## FSC1. Fix the actual law and one master clock

Use exactly FCC's actual GMS/DBP source law, fresh B/REST categorization,
and future-only terminal-Doob pair. Fix R>0 and ONE selected master B
clock with c1=int q nu_B(dtheta,dq)<infinity. Its finite bands reveal
labels of this same actual law; A acceptance and the physical old and
recent populations are unchanged. For a_j decreasing to zero set

    S_j=a_j^(3/2),  A_j=diag(S_j^2 I_d,R^2 I_d).

Choose a good lag ell_j in [a_j,2a_j] AFTER S_j is fixed. Observe by
the degree-three Student density on all 2d phase coordinates

    p_(A_j)(z)=c_(2d) det(A_j)^(-1/2)
                         (1+z^T A_j^(-1)z)^(-(2d+3)/2),

and the usual independent, retained future Gaussian Gram Sigma.
Do not reveal the Student mixing temperature. Every derivative used
for chronology holds A_j and the upper-q cutoff fixed. Countable
intersection over finite clock bands and any temporary Gaussian
regularizations gives the FWC/PBC good-lag choice.

## FSC2. The existing payments transfer by bounded full-phase scores

For D=A_j, every positive population after this common observation
and any further Gaussian convolution satisfies

    |D^(1/2) grad log density|<=C_d.

The same normalized second-derivative and polynomial shift-moderation
bounds hold. In particular its v derivative bounds and moderation
under a physical velocity jump depend on R, not on S_j. Thus the TSO
state tests, PRV same-old observation contraction, terminal source
bounds and initial-right-trace argument retain their constants.
The Student x/v coordinates need not be independent for any of these
steps. The finite-band FWC proof and fixed-positive-S current passage
use only the displayed derivatives, finite noise second moments and
the actual bounded physical velocity moments.

If beta<=K mu is a positive future-prior remainder, the PSR mixture
identity gives, with the common old measure of mass M,

    -C K M D^(-1)<=Delta J_psi<=C K M D^(-1).

Consequently the Gaussian transport-correction perturbation and the
two Gaussian heat-loss perturbations are bounded respectively by

    C K M c1 [ell_j^2/S_j^2+ell_j/(S_j R)],
    C K M c1 [ell_j^2/S_j^2+1/R^2].

Since ell_j is comparable to a_j, each is at most C_R K M/ell_j.
The actual remainder K<=C min(ell_j/h,1) therefore pays C_R/h,
uniformly in all finite bands, including empty clocks. No inverse
Gram estimate or stable-order restriction is used. Gaussian amplitude
faces likewise cost only C N c1[ell_j^3/S_j^2+ell_j/R^2]<=C_R N.

Combining the audited actual chronology, state/source and Palm
payments gives the same distributional fixed-lag identity

    P_phys,j = d_s F_j + F_j/h + E_j,
    ||E_j||_TV <= C_T/h.                             (FSC1)

The constant is independent of j. This is an alternative observation
family; it does not assert that its entropy equals FCL's entropy at
positive blur or in the limiting diagonal.

## FSC3. The shear is only the Student part of the physical current

On each retained clock fiber put r=n/m,

    R_A=(I+|A^(1/2)D|)^(-1),
    U=grad R_A n-r grad R_A m,
    I_ab=int m (partial_a r)(partial_b r)/(1+r),
    J=[[0,I],[0,0]],  H(A)=JA+AJ^T.

The Student relative noise flux is j_A=-(A U)_v. Holding the physical
prior and the Gaussian covariance fixed, RCA's exact identity is

    P_A=-int j_A.grad_x log(1+r)=-partial_(H(A)) F(A).

There is also the Gaussian relative noise flux

    j_G=-m[ Sigma_vx grad_x r+Sigma_vv grad_v r ].

Therefore the actual physical velocity current in FSC1 is exactly

    P_phys=P_A-Q_G,
    Q_G=P_A-P_phys
       =-Sigma_vx:I_xx-Sigma_vv:I_vx
       =tau sum q[a I_(x theta,x theta)-I_(x theta,v theta)]. (FSC2)

The Student shear is NOT the complete FCC current in the presence
of the future Gaussian observation. For a physical prior independent
of that clock, the exact GHC identity gives E Q_G=L_tilt-L_v.
For the actual terminal-Doob pair compare with its independent
physical base and use FSC2's bounded-remainder estimates. This gives

    E Q_G=(L_tilt^Doob-L_v^Doob)+e_j,
    int |e_j| ds<=C_T/h.                            (FSC3)

This is the paid Gaussian-response comparison, not an extra favorable
dissipation. A sufficient current bound must control P_A-Q_G, or
equivalently P_A-L_tilt^Doob+L_v^Doob up to FSC3's paid error.

## FSC4. A liminf is enough; shared temperature is not discarded

Let D_h^R(s) be the unlabelled physical regularized entropy after the
fixed velocity Student p_R observation, using the exact actual source
pair in FCC. The velocity marginal of p_(A_j) is exactly p_R, and

    p_(A_j) => delta_0(dx) p_R(v)dv,
    Sigma_(ell_j) -> 0 in probability.

The full-phase Student coordinates share a temperature. Thus this
weak convergence does NOT in general imply equality of entropies:
the small spatial coordinate can retain an additional noise label.
The direction needed for an upper-bound closing argument is only

    int_0^T0 D_h^R(s) ds <= liminf_j int_0^T0 F_j(s) ds. (FSC4)

Here is a direct proof avoiding a fiberwise entropy-limit assertion.
First average the future-clock-labeled observed old/recent measures;
joint convexity of the perspective says their unlabelled entropy is
at most the averaged labeled F_j. The clock-independent physical base
converges weakly, on the product time/phase space, to the physical
pair observed by p_R. This follows from the displayed weak noise
limit and the independent future Gaussian covariance tending to zero.
The actual old terminal-Doob perturbation has total variation O(ell_j),
the current recent attenuation tends to one, and its positive future
remainder has total variation O(min(ell_j/h,1)). Thus, at FIXED h,
the averaged actual pairs have the same weak limit. Generalized
relative entropy lower semicontinuity on this product space proves
FSC4. The finite fixed-h cap guarantees finite masses and entropies;
no uniform bound on the shared-temperature information is required.

## FSC5. The remaining sufficient premise

The same initial source condition Z_h(0)=0 gives the BV right trace

    F_j(0+)<=C M_0 psi(C min(ell_j/h,1)) -> 0

at fixed h, independently of the observation kernel. The final left
trace is nonnegative. Hence FSC1 implies

    h^(-1) int_0^T0 F_j
       <=int_0^T0 P_phys,j + F_j(0+) + C_T/h.

If for each small h one can prove on such good lag slices

    limsup_j int_0^T0 E[P_A,j-Q_G,j] ds <= C/h,      (FSC5)

then FSC4 gives int D_h^R<=C+C_T uniformly in h, exactly as required
by the actual RSE/TCP contradiction in FCC. No current convergence
as S_j tends to zero is needed. The same signed upper bound for
P_A alone is not FSC5 unless the Gaussian term is separately paid
with its correct sign. The shear estimate |P_A|<=C N R/S_j diverges
and does not establish FSC5. No actual time/shear rectangle or strict
entropy coefficient has been proved here.

## FSC6. Natural-cutoff variant isolates the Student shear from above

There is a second legitimate choice, using SGC's independently audited
signed Gaussian payment. Keep the SAME master fresh B channel, but
for the j-th observation restrict it to q<=Q_j=Q0 a_j^(2/sigma).
Fix this restriction and S_j=a_j^(3/2) before choosing a good
ell_j in [a_j,2a_j]. Its first-q moment is bounded by that of the
master clock, so every payment in FSC2 remains valid. The spatial
Student scale is larger than the natural kinetic scale for sigma<2;
it still tends to zero and does not obstruct FSC4's liminf argument.

Write Sigma=[[A2,-A1],[-A1,A0]], where
A_k=tau sum q a^k theta theta^T. SGC gives the exact Gaussian physical
current P_G=-Q_G and its square-completion upper bound

    P_G<=C N R^(-2) tr(A0 A1^(-1) A0).

For the full natural-cutoff clock its expectation is at most
C_R N_* ell_j^(2/sigma-1), uniformly over the comparable lag strip.
The current is first passed from finite bands at fixed positive S_j;
no inverse-moment bound uniform over empty finite bands is asserted.
The full-phase Student velocity score supplies the required J_vv
bound independently of S_j and of the clock-dependent latent pair.
Consequently

    E P_phys,j <= E P_A,j+C_R ell_j^(2/sigma-1).     (FSC6)

Since 2/sigma-1>0, the sufficient premise FSC5 can now be replaced by

    limsup_j int_0^T0 E[-partial_(H(A_j)) F_j] ds<=C/h. (FSC7)

This is a SIGNED upper-bound reduction, not the assertion P_phys=P_A
or an absolute estimate of Q_G. It uses SGC's spanning angular lower
activity and natural cutoff, in contrast to FSC1--5's fixed-cutoff
version. The actual Student shear estimate FSC7 remains unresolved.

## FSC7. The fixed master clock also permits a Student-only upper criterion

At the O(1/h) precision needed in FSC5, the fixed master clock can
already use FSC3. Its L_v^Doob is the ordinary nonnegative COMMON
heat loss of the actual terminal-Doob pair with its physical prior
held fixed during the extra vertical Gaussian addition, exactly as
defined in RFS6. It is not a bare Palm-prior Bregman. Bounded velocity
scores give

    0<=L_q^vertical(U_D)<=C_d tau q N_D/R^2.

The conditional recent mass N_D is bounded uniformly by N_*. Since
the other common heat loss L_tilt^Doob is nonnegative, FSC3 implies

    int_0^T0 E P_G ds
       <=int_0^T0 L_v^Doob ds+int_0^T0 |e_j| ds
       <=C_(R,T0) c1 N_*+C_T/h.                     (FSC8)

Thus a signed upper bound of the form FSC7 for P_A ALONE also suffices
in the fixed-cutoff family, after this explicit additional O(1/h)
payment. No lower bound on P_G, no absolute bound for it and no
uniform inverse moment over finite bands is used. The actual incoming
Palm-prior cost remains the separate PRV term already included in
FSC1. The natural-cutoff SGC version is stronger, paying a quantity
that tends to zero; it is not necessary for this conditional closing
criterion. Both versions leave the same Student shear premise open.
