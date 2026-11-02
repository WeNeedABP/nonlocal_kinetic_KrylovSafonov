# Physical weights with an independently resampled observation clock

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact positive-observation physical-weight identity; independent
audit requested. The actual B clock and the auxiliary observation clock
are distinct. This does not insert an FCE strict coefficient into the
full physical entropy.

## IOC1. Keep the two clocks and their labels separate

Let mu_s,n_s be the actual physical whole/recent populations, with
their predictable-state and RECEIVING-source convention

    T mu=c_mu+S_all,
    T n=c_n+(S_tr-n)/h,  T=partial_s+v.grad_x.

Fresh actual B/REST categorization selects a deterministic even B
velocity row j(dw)=int Q_q(dw)nu_B(dq), with no A birth at B jumps.
Here Q_q is its actual physical mark law; it need not be Gaussian.
The actual past B labels are averaged BEFORE taking entropy. Actual
future B labels, if displayed for these physical current weights,
are redundant by independence from the physical past.

Separately sample a Poisson observation clock Ctilde, independent of
the entire actual path and all its category seeds. Its points in
(s,t] carry intensity da nu_tilde(dtheta,dq), and build only the
Gaussian observation covariance

    Sigma_(s,t)=tau sum q L_a L_a^T,
    L_a=(-a theta,theta),  a=point_time-s.

Retain Ctilde as an observation label. Also retain a fixed Student
background, either p_R in velocity with positive spatial blur, or a
full-phase Student with A>0. The resulting pair on each auxiliary
clock fiber is U=(m,n), and Fbar(s,t)=E_Ctilde H_psi(U).
All backgrounds and both clock cutoffs are fixed during derivatives.

Use finite auxiliary bands first. Fixed positive observation bounds,
finite physical moments and int q nu_tilde<infinity justify the
infinite-band limit just as in GHC/PSR; no zero-spatial-blur current
limit is claimed here. If an actual future B label is later used for
terminal Doob weights, its chronology must be added separately.

## IOC2. Exact physical, Student and Gaussian current split

Let P_St denote the relative current of the Student noise, and let
P_phys be the current of the actual physical velocity posterior.
With J the regularized relative Fisher matrix, the exact Gaussian
correction on each fiber is

    Q_G=P_St-P_phys
       =tau sum q[a J_(x theta,x theta)-J_(x theta,v theta)].

The physical prior is independent of Ctilde, so GHC's Mecke calculation
is exact for this resampled clock:

    E Q_G=L_tilt^tilde-L_v^tilde.                    (IOC1)

Both L terms are COMMON heat losses of the same prior and rest-clock
observation, with the extra Gaussian direction L_(t-s) or L_0.
There is no actual B insertion in IOC1. In particular its use does
not change the actual physical row or identify Ctilde with B.

For full-phase Student observation,
P_St=-partial_(J_kin A+A J_kin^T)H_psi, with the actual prior and
the auxiliary Gaussian covariance held fixed. A temporary static
velocity Gaussian would add its own vanishing commutator and must
be removed or retained explicitly.

## IOC3. Two-time weak derivatives for physical current weights

Write C_actual for the entropy pairing of the actual physical state
operators after observation. The physical source/death term is

    S_psi=int log(1+r)(S_tr,obs-n)/h
                 +[log(1+r)-r] S_all,obs.

This uses predictable physical weights in the state operator and
RECEIVING birth sources, so no A endpoint is counted twice. The
independent auxiliary clock gives

    partial_s Fbar=E P_St+C_actual+S_psi+L_v^tilde,
    partial_t Fbar=-L_tilt^tilde.                   (IOC2)

For the first identity, moving the current endpoint rotates each
remaining Gaussian direction and contributes Q_G. Its addition to
the physical transport current is P_St. Deleting a retained auxiliary
point at age zero increases entropy by its vertical COMMON heat loss
L_v^tilde. For the second identity, adding a point at terminal age
t-s decreases entropy by L_tilt^tilde. Neither operation changes
the actual physical prior, so the finite Janossy/weak-Leibniz argument
has no auxiliary-clock Palm-prior response. These formulas hold in
distributions, with the same good-slice qualification when needed.

Along a fixed lag ell=t-s this becomes

    d_s Fbar=E P_St+C_actual+S_psi
                                +L_v^tilde-L_tilt^tilde
             =E P_phys+C_actual+S_psi.              (IOC3)

The second equality is the full signed cancellation IOC1. Resampling
has not created a second copy of a favorable heat term.

## IOC4. Actual B dissipation and the matched-kernel case

For a common physical jump channel Q define

    J_Q(U)=-DH_psi(U)[Q U-U],
    L_Q(U)=H_psi(U)-H_psi(Q U),
    B_Q(U)=H_psi(Q U)-H_psi(U)-DH_psi(U)[Q U-U].

Joint convexity gives B_Q>=0, data processing gives L_Q>=0, and

    J_Q=L_Q+B_Q.                                   (IOC4)

Since the actual B state weights are predictable and B causes no
birth, averaging actual B events produces the WHOLE common-generator
dissipation

    C_B=-E_Ctilde int J_(Q_q)(U)nu_B(dq)=:-J_v^B.

This assertion requires averaging actual PAST B labels before entropy.
If they are retained as a full static label, the conditional density
instead has scheduled jumps whose entropy decrement is L_Q. The
missing B_Q is precisely a label-mixture effect; the two entropies
cannot be interchanged.

If, and only if for this matching step, the actual selected Q_q is
the same centered Gaussian heat channel as the auxiliary vertical
atom, with the same intensity and temperature, then

    J_v^B=L_v^tilde+B_v^tilde.

Write C_rem for ALL remaining state terms, including the finite A
predictable state and the REST state. Thus C_actual=C_rem-J_v^B,
and equations IOC2--3 give

    partial_s Fbar=E P_St+C_rem+S_psi-B_v^tilde,
    d_s Fbar=E P_St+C_rem+S_psi
                                  -B_v^tilde-L_tilt^tilde. (IOC5)

This is a legitimate favorable Bregman term in the Student-current
formulation. Replacing P_St by P_phys via IOC1 yields exactly

    d_s Fbar=E P_phys+C_rem+S_psi-J_v^B.             (IOC6)

Thus it is the actual selected vertical dissipation, not an additional
gain surviving independently of that dissipation. For truncated
physical Gaussian marks, different temperatures or different rows,
keep J_v^B and the two auxiliary L terms separately; equality of
clocks or channels is not available merely from a common symbol q.

If the auxiliary clock is HIDDEN before entropy instead, its boundary
generator is the full J, rather than L; the corresponding HFC identity
has J_v^tilde-J_tilt^tilde and, in the matched case, only -J_tilt^tilde
after the actual B cancellation. That is a different entropy and
does not justify adding its Bregman terms to IOC5.

## IOC5. What resampling really repairs

For terminal Doob weights, conditional on the ACTUAL future B clock
and the actual past, the physical prior can depend on that actual
clock but remains independent of Ctilde. Therefore IOC1 is still exact
in Ctilde for each such actual-clock prior. No auxiliary Gaussian
prior-response estimate is needed. Actual-clock turnover, actual
postweights and their PRV source-energy terms remain separate.

A current-state observation using Ctilde and independent observation
noise may also be included as initial information for an FCE argument
over [s,t]: the actual future B clock remains Poisson and independent
of that initial observation. This repairs the earlier objection to
building the observation from the SAME B clock. It does not identify
the contracted clock-posterior entropy with the full spatial entropy:
the already measurable current recent weight Z_h(s) contributes no
new future-clock information at all. An exact identity connecting
the FCE strict fraction to the needed F/h term is still required.
