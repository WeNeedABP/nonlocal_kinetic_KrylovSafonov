# Bridge log-loss moments and the actual auxiliary matrix current

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **BGM35**.
Status: **proved auxiliary current estimate; independent audit requested**.

GLM35's posterior-noise comparison applies to each fixed actual bridge
prior before the bridge cutoff is integrated. This supplies all fixed
velocity derivative orders and, in particular, pays the complete signed
matrix current of the inserted diffusion. The original physical
transport range is still a different current and is not replaced.

## 1. Exact source and observed bridge priors

Use NBA35, revised **37cadb0d85c5a75baa0c101d703c6028cf8c5f70**,
audited at **857308e812ba80672949775a59e1d85bde222e95**. Its fixed
original source mu has an exact common bit field X in [0,1], with

    X(z)=I at mu-almost every sender,
    D_X=int mu(dz,dI)int |X(z+w)-I|nu(dw),
    beta=sigma/2 in (0,1).

For each A>0 let muhat_A be the normalized NBM bridge occupation,
including any retained latent incoming row, variance a<=A and fraction.
Its actual raw added occupation is

    bhat_A=zeta_A muhat_A,
    zeta_A=c_beta A^(1-beta)/(1-beta).                (B1)

The observation keeps b=(t,x), hides the original source and bridge
variables, and adds independent velocity Gaussian noise sqrt(theta A)Z.
At fixed theta>0 write its two densities u_(i,A,theta), their sum u,
posterior p, and U=p(1-p). All are disintegrated over the same base
marginal, which may be singular. Put

    H_l(A,theta)=int u sum_i p_i[-log p_i]^l,
                                                     l>=1, (B2)
    W_k(A,theta)=int muhat_A E_Z[
                      |Z|^k(-log p_I(b,V+sqrt(theta A)Z))]. (B3)

For the log moments theta=0 also denotes the true unblurred bridge
phase posterior; derivatives below always use theta>0.

## 2. Every finite log-loss moment has the natural variance integral

For every fixed l>=1 and every fixed theta in a bounded interval,

    int_0^infinity H_l(A,theta) A^(-beta)dA/A
                                       <=C_(l,theta) D_X. (B4)

Here and below a constant may depend on a fixed upper bound for theta;
derivative constants may also depend on a positive lower bound.

The source used for this extension is GLM35,
`contact_all_gaussian_logloss_and_noise_moments.md`, exact
**34ebbaab128b6b5be3fee49158d1291445bf6d58**, independently audited at
**110ac0b9219b696a88719fe806dae6983095df83**. Its complete statement
was read. It proves both the sourcewise estimate

    int_0^infinity [-log P_r X_I(z)]^l r^(-sigma)dr/r
                     <=C_l int |X(z+w)-I|nu(dw),     (B5)

and comparison, up to C_l, of the true posterior's l-th log loss with
that of any single binary decoder.

Fix theta_max>=theta and choose decoder variance

    R_A^2=3(1+theta_max)A,
    d_A=P_(R_A)X.

After the bounded q/bar_q tilt is removed in the favorable upper
direction, a bridge with a=A u and fraction s has Gaussian input
variance r_A^2=A(us+theta)<=(1+theta_max)A. Thus R_A^2>=3r_A^2.
The negative-exponent OU argument of GLM L8 gives

    E[(P_(R_A)f(v+r_A Z))^(-1)]
                    <=[P_sqrt(R_A^2+r_A^2)f(v)]^(-2). (B6)

To check the unequal version, put rho=r_A/sqrt(R_A^2+r_A^2)<=1/2.
The reverse OU norm inequality from exponent p0=1-2rho^2>=1/2 to
exponent -1 gives an upper inverse moment with exponent 1/p0<=2.
Since 0<=f<=1, the displayed exponent 2 is a valid enlargement.
At r_A=0 it follows directly. Regularize f by (f+epsilon)/(1+epsilon)
and decrease epsilon to zero.

For L=-log P_(R_A)f(v+r_A Z) and
q=-log P_sqrt(R_A^2+r_A^2)f(v), B6 implies

    E L^l<=C_l(q+q^l),                              (B7)

including the linear gain when q is small. This is GLM's exponential
tail integration, with no lower bound on f.

Use B7 and the decoder comparison before integrating the entire bridge
mixture. Its parameter density is (1-beta)u^(-beta)du ds; the tilt
q_original/bar_q is bounded. For each fixed u,s,theta, the radius
sqrt(R_A^2+r_A^2) is a fixed structural multiple of sqrt(A).
The substitution of that radius in B5 therefore proves B4 by
nonnegative Fubini. No hidden mark or fraction is exposed to the
posterior. No derivative in the varying cutoff A is used.

## 3. Original extra-noise moments and all velocity derivative orders

At EACH fixed A, muhat_A is a single fixed finite prior. GLM's
pointwise-scale posterior-noise comparison applies to it verbatim:

    W_k(A,theta)<=C_(d,k) H_(1+k/2)(A,2theta).        (B8)

Its Z is exactly the independent EXTRA Gaussian in B3, rather than a
posteriorly refitted or bridge noise. Integrating B8 and applying B4
gives

    int_0^infinity W_k(A,theta) A^(-beta)dA/A
                                             <=C_(k,theta)D_X. (B9)

Let eta be a velocity multiindex of order m>=1. Fixed-scale Gaussian
quotient calculus, as in GLM L18--19, now proves

    int_0^infinity A^(m/2-beta)
                       int u|D_v^eta p| dA/A <=C_(m,theta)D_X, (B10)
    int_0^infinity A^(m-beta)
                    int u|D_v^eta p|^2/U dA/A <=C_(m,theta)D_X. (B11)

The convention is zero on a pure posterior fiber. Let L_A be any
bounded scalar or fixed finite matrix label on the ACTUAL latent
muhat_A prior, with norm at most L. It may depend arbitrarily on A.
For fixed A,theta let L_i be its colour-conditional observed mean and
Delta=L_1-L_0. Then

    int_0^infinity A^(m-beta) int uU[
       |D_v^eta log u|^2+L^(-2)|D_v^eta Delta|^2] dA/A
                                             <=C_(m,theta)D_X. (B12)

The same estimate holds with either individual L_i. No derivative of
the physical label is taken. Only the independent Gaussian likelihood
is differentiated. B8 makes this legitimate even though the original
prior itself varies with A.

There is also a direct first-order check using fixed-A de Bruijn:

    partial_theta H_1(A,theta)
                   =(A/2)int u|D_v p|^2/U.

Integrate theta on a fixed positive interval and then A. B4 gives the
corresponding theta-averaged B11. This is legal fixed-prior differentiation;
it is not differentiation in the cutoff A. B8--12 provide the stronger
fixed-theta and higher-order statements without that shortcut.

## 4. The actual inserted diffusion matrix is an admissible label

On NBM's normalized-duration bridge, the actual bracket per unit
added time is

    B_lat=bar_q(z,a) tau_(z,a)(Y_s/sqrt(s)),

with structural positive lower and upper matrix bounds from SDR.
Let L_A=B_lat/2, the actual generator matrix. This is a bounded latent
label in B12; it retains the incoming row, source and actual bridge.
Let Q_A^Sh be the Shannon first variation of the two EXACT observed
matrix moments div_v div_v(K_(theta A)[L_A muhat_(A,i)]).

GCS35's same-carrier identity, exact
**fc69b4205fd4ee37a6f6ac55bb3f653e0674971b**, audited at
**a027d33fdad931547539fd982cbee947901e126d**, gives

    Q_A^Sh>= (lambda_L/2)int u|D_v p|^2/U
       -C int uU[|D_v Delta|^2+|Delta D_v log u|^2]. (B13)

The reversed mean matrix in the positive term is retained exactly as
in GCS; the displayed ellipticity lower bound only weakens it. The
original matrix is not replaced by a receiver-selected coefficient.
Both coefficient-gradient and density-score terms in B13 are paid by
B12 at m=1.

Multiply by the actual occupation factor zeta_A and integrate dA/A.
Since zeta_A is a structural constant times A^(1-beta),

    int_0^infinity (zeta_A Q_A^Sh)_- dA/A <=C D_X.    (B14)

The positive Fisher reserve in B13 remains available. The analogous
Brier matrix current has the same negative-part bound. Thus this is
a signed, full-matrix estimate on the ACTUAL inserted diffusion
carrier, over all original variance cutoffs, with O(alpha) native cost.

## 5. Exact source identity and the retained physical-clock gate

For a compact smooth phase test phi and each immutable colour, the
actual bridge Dynkin identity says

    int L_A:D_v^2 phi dbhat_(A,i)
      =int mu_i(dz)int q(z,w)[phi(z+w)-phi(z)]nu_A(dw), (B15)
    nu_A(dw)=c_beta int_0^A a^(-1-beta)g_a(w)da dw.

The right side is read in its original even paired convention. All
true terminal jump receivers are included. B15 follows first on
finite marked truncations and then by the square-integrable small-mark
bound and the finite expected added clock. It is an occupation identity
for the existing original law; it does not restart a process at a
receiving state or assert original source validity during the inserted
excursion.

B14 therefore pays a real auxiliary local current whose weak endpoint
source is exactly the selected original jumps. It does not identify
that auxiliary carrier with the physical carrier carrying Y. During
the inserted pieces t and x freeze, and NBM's conserved first flux
does not remove its additional pressure divergence. No spatial
observation budget or kinetic clock interchange is included in B10--15.

The next task is to combine this paid matrix current with the SAME
physical transport identity, retaining that pressure/current difference.
