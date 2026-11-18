# BGC30 — Actual Gaussian sender-score coercivity near the true height boundary

**18 November 2026, version 1. Status: proved auxiliary current estimates;
independent audit requested.** This applies BRC30 to the actual
Gaussian-plus-seed receiving dual. It retains the true sender, the full
original even row, all physical marks, and every nonnegative receiver
height. It gives a quantitative positive sender-score term and makes its
two remaining copy obstructions explicit.

Sources: BRC30 f2da30cf0097c690ce01baa98dffab6768c9531a;
HPC30 13fe94d49f16e503a0c12362478f74c3f65c6eea;
FCS30 82e47253d6f5345d321d971d4ae1b11bd085ead9;
GHT30 v2 a2fe314a692fe2958f16d5e988589b23226fb020.
No affine-log-dual assumption is made in Sections 1--4 below.

## 1. Actual dual and true lower height boundary

Use the two actual weighted populations
\[
 \nu_i=\Phi(h_i)\mu_i,\qquad h_i\ge0,\qquad
 \Phi^{1/3}\ \hbox{convex},\quad
 \zeta_i=-\Phi'(h_i)/\Phi(h_i)>0.
\]
Their actual observation is the same Gaussian-plus-seed kernel:
\[
 Q_i(y)=\int G_{\Gamma_r}(y-M_rz-s)\,\nu_i(dz)\rho_r(ds),
 \quad F=Q_0^{1-p}Q_1^p,\quad
 b_i=F/Q_i,\quad C_i=K_r^*b_i .
\]
Let \(\omega_0=1-p,\omega_1=p\), and write
\[
 d_i(z)=\nabla_v\log C_i(z),\quad
 a_i(z)=h_i(z)\zeta_i(z)/3,\quad
 \beta_r=\|\Gamma_r^{-1/2}D_r\|^2,\quad D_r=(rI,I).
 \tag{1}
\]
The actual source-free height clock is increasing and remains available;
the estimates below may drop it.

At a fixed sender, the actual two receiving log increments satisfy
\[
 A_\pm=\log[C_i(z_{\pm w})/C_i(z)]
   \ge\pm d_i(z)\cdot w-\tfrac12\beta_r|w|^2 .
 \tag{2}
\]
The unchanged actual seed is part of the positive Gaussian mixture.
The finiteness and classical/positive-regularization interface is the one
in HPC; no density of the original phase law is required.

## 2. Full original-mark bound without affine log

Let \(I_{d,\sigma},J_{d,\sigma},a_*\) be the explicit BRC constants, for
the ACTUAL row bounds
\(0<\underline q\le q_i(z,w)\le\overline q\).
Assume \(a_i(z)\le a_*\). Put
\[
 K_{d,\sigma}=|S^{d-1}|\,2^{-\sigma/2}
        [(2-\sigma)^{-1}+\sigma^{-1}].
\]
The normalized true native jump block at that sender obeys
\[
 \boxed{\quad
 {\cal J}_i(z)\ge
 \frac{\underline q I_{d,\sigma}}8|d_i(z)|^\sigma
       -\frac{9\overline q}2K_{d,\sigma}\beta_r^{\sigma/2}.
 \quad}
 \tag{3}
\]
To prove it, use the increasing BRC scalar lower model at the two lower
dual values in (2). Its slope is at most \(1+a_i\le2\).
Writing \(u(t)=1-e^{-t/2}\), the paired bound becomes
\[
 \frac12u(|d_i\cdot w|)^2
   -18\min\{u(|d_i\cdot w|)^2,a_i^2\}
   -9\min\{\beta_r|w|^2/2,1\}.
\]
The true lower receiving cap pays the region
\(\beta_r|w|^2/2>1\), exactly as in BRC.
Multiply by the actual row, include the generator pairing factor \(1/2\),
and integrate every stable mark. The first two terms give BRC(11)--(12);
the last radial integral is exactly
\(K_{d,\sigma}\beta_r^{\sigma/2}\).

The final negative term in (3) is a CRUDE Gaussian semiconvexity price.
It is not small when the Gaussian amplitude decreases. The stronger
actual estimate remains BRC(7), which retains
\[
 D_w=\tfrac12\log[C_i(z_w)/C_i(z_{-w})],\qquad
 L_w=\tfrac12\log[C_i(z_w)C_i(z_{-w})/C_i(z)^2]
\]
and charges only \(9\min((-L_w)_+,1)\). One cannot add the positive
terms from these two alternative lower bounds for free.

For an actual sending subset \(S_i\subset\{a_i\le a_*\}\), multiply (3)
by \(\omega_i\nu_i(dz)C_i(z)\) and sum. This is an algebraic partition of
the current at the SAME optimized dual. It is not a killed or restarted
law and introduces no implicit gate receipt.

## 3. Exact Gaussian-copy decomposition and the bounded-score comparison

Use the compatible convention
\[
 \Gamma_r=2\theta\int_0^r
       s^{2/\sigma-1}D_sD_s^{\mathsf T}\,ds .
\]
A direct two-by-two inversion gives the exact value
\[
 \beta_r=\frac{1+2/\sigma}{\theta r^{2/\sigma}} .
 \tag{4}
\]
The pure Gaussian covariance copy is
\[
 {\cal D}_{G,r}
 =\theta r^{2/\sigma-1}
      \sum_i\omega_i\int F(y)
              |D_r^{\mathsf T}\nabla_y\log b_i(y)|^2\,dy .
 \tag{5}
\]

For the actual reverse-output posterior
\[
 \widehat\pi_i(dy,ds\mid z)
  =G_{\Gamma_r}(y-M_rz-s)b_i(y)\rho_r(ds)\,dy/C_i(z),
\]
Gaussian integration by parts gives
\[
 d_i(z)=E_{\widehat\pi_i}
                   [D_r^{\mathsf T}\nabla_y\log b_i(y)] .
\]
The joint-measure identity from HPC/FCS and conditional variance yield
the EXACT positive decomposition
\[
 \begin{split}
 {\cal D}_{G,r}
 =\theta r^{2/\sigma-1}\sum_i\omega_i\int\nu_i C_i
 \big\{|d_i|^2+
       \operatorname{Var}_{\widehat\pi_i}
            (D_r^{\mathsf T}\nabla_y\log b_i)\big\}.
 \end{split}                                               \tag{6}
\]
The variance is the squared-vector conditional variance.

Restrict now only the sender-score term to
\[
 S_i=\{a_i\le a_*,\ |d_i|^2\le\beta_r S\},\qquad S>0,
\]
and call this term \({\cal D}_{\rm send,S}\).
The positive term of (3) is at least
\[
 c_*\,(1+2/\sigma)^{-(2-\sigma)/2}
       \theta^{-\sigma/2}S^{-(2-\sigma)/2}
            {\cal D}_{\rm send,S},
 \quad c_*=\underline q I_{d,\sigma}/8 .
 \tag{7}
\]
Indeed \(|d|^\sigma\ge(\beta_r S)^{-(2-\sigma)/2}|d|^2\)
on this subset. Substitution of (4) cancels every power of \(r\).

Thus a Gaussian amplitude satisfying
\[
 \theta\le
 \left[\frac{c_*}{2}
         (1+2/\sigma)^{-(2-\sigma)/2}\right]^{2/\sigma}
           S^{-(2-\sigma)/\sigma}
 \tag{8}
\]
makes that positive term at least twice the restricted sender copy.
This is polynomial dependence on the score cutoff.

Equation (8) does NOT absorb the whole copy. The negative term in (3)
still has size
\(C\overline q\theta^{-\sigma/2}r^{-1}\) times the sending risk mass,
and the conditional variance in (6) is still present. These two
obligations cannot be erased by choosing a smaller covariance.

## 4. Actual sender-height and sender-score flags

Here are precise flag bounds that use actual input information.
They do not pay a new physical stopping current.

Suppose \(\mu_i(1)\le1\), \(\Phi(h)=e^{-P(h/\alpha)}\), and
\[
 \int(h_i/\alpha)\,\mu_i\le H_i .
\]
Let \(x_*\) solve \(x_*P'(x_*)/3=a_*\).
The weighted bad-height mass satisfies
\[
 B_i:=\int_{\{a_i>a_*\}}\Phi(h_i)\,d\mu_i
       \le H_i/x_* .
\]
With the actual full dual unchanged, positive-subchannel Holder gives
\[
 \int_{\{a_i>a_*\}}\nu_i C_i
       \le B_i^{\omega_i}V_{1-i}^{\omega_{1-i}},
 \qquad V_i=\nu_i(1).
 \tag{9}
\]
For \(P(x)=x/c+(x/L)^m\) and a FIXED ratio \(L/c\),
\(x_*=c z_*\), where \(z_*>0\) is fixed. Thus the corresponding total
first-variation mass is \(O(c^{-p})\) when the actual \(H_i\) are bounded.

The score version follows from conditional Jensen for the reverse
Gaussian score and the actual OAC/FAL input-flag estimate:
\[
 \sum_i\omega_i
   \int_{\{a_i>a_*\}}\nu_i C_i|d_i|^2
 \le C_n\beta_r
   \sum_i V_i^{\omega_i-\omega_i/4}
           B_i^{\omega_i/4}V_{1-i}^{\omega_{1-i}} .
 \tag{10}
\]
No flag independence from the observation is used.

Separately, HPC's exponential Gaussian-score identity and reverse
conditional Jensen give
\[
 \int\nu_i C_i
       \exp\!\left[\frac{\omega_i|d_i|^2}{4\beta_r}\right]
       \le2^{n\omega_i/2}V_0^{1-p}V_1^p .
\]
Consequently
\[
 \sum_i\omega_i\int_{\{|d_i|^2>\beta_r S\}}
                  \nu_i C_i|d_i|^2
       \le C_n\beta_r V_0^{1-p}V_1^p e^{-pS/8}.
 \tag{11}
\]
For example apply
\(x{\bf1}_{x>S}\le(8/(e\omega_i))
e^{-\omega_iS/8}e^{\omega_ix/4}\), then sum the slot weights.
Equations (10)--(11) price the excluded SENDER-copy pieces after
multiplication by \(\theta r^{2/\sigma-1}\).
They do not price the reverse conditional variance or the original
native current on those excluded inputs.

## 5. Remaining actual-time obligation

BRC's lower-boundary reserve therefore has a genuine general-population
Gaussian sender-score consequence with polynomial amplitude dependence.
The receiving heights, original rows, seed, and optimized dual are all
the actual ones.

The available estimates still leave:
1. the negative even-log curvature of the actual dual, or its much
   cruder semiconvexity substitute in (3);
2. the reverse-output variance part of the Gaussian copy;
3. a legitimate full physical-time treatment of larger sending heights.

The ordinary input-height estimate and the flag bounds alone do not
remove those terms or justify a law change. In particular, their
pointwise \(1/r\) copy bounds cannot be integrated to a moving zero
fine age without the actual low-risk/fine payments. No general
moderate-risk or target closure is claimed.
