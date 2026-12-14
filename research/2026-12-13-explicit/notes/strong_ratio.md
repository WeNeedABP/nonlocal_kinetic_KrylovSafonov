# Gaussian sign projection and the positive excess

This note proves an estimate used to sharpen the all-dimension contrast bound. It applies at an energy optimizer with the two moment conditions below. The optimizer construction, scalar integration in the order and transfer to the PDE are separate arguments.

## 1. A weighted Gaussian bound

Let $G$ be a standard Gaussian in any dimension, and write $P_0,P_2$ for orthogonal projection onto the constants and centered quadratics in $L^2(G)$. Set $P_* = I-P_0-P_2$. For every real $F\in L^2(G)$,

$$
 (\mathbb E |F|)^2\le \|P_0 F\|_2^2 + a\|P_2 F\|_2^2+b\|P_* F\|_2^2,
 \qquad a=\frac{173}{200},\quad b=\frac{17}{5}.
 \tag{1}
$$

**Proof.** For a quadratic $Q(G)=c_0+G^T A G$ with symmetric $A$ we first show

$$
 \operatorname{Var}|Q|\ge (1/2-1/\pi)\operatorname{Var} Q.
 \tag{2}
$$

Take an independent copy $G'$ and set $G_\theta=G\cos\theta+G'\sin\theta$. For each realized pair,
$Q(G_\theta)=A_0+B\cos(2\theta-\psi)$ for some constants. A shift by $\pi/4$ separates the two cosine arguments by $\pi/2$. The circle mean of the squared difference of the absolute values is at least $1-2/\pi$ times that of the squared difference of the original values. Indeed when $B\ne0$, after a shift and rescaling the ratio is $2 I(x)$ for $x=\sqrt{2} A_0/B$ with

$$
 I(x)=\mathbb E_{\phi}\min\{(x+\cos\phi)^2,\sin^2\phi\}
$$

and uniform angle $\phi$, by $(|a+b|-|a-b|)^2=4\min(a^2,b^2)$. This even function has minimum $I(0)=1/2-1/\pi$. For $0<x<1$ put $L=(-x-\sqrt{2-x^2})/2$, $U=(-x+\sqrt{2-x^2})/2$. Differentiating under the integral (ties have measure zero) gives
$$
 I'(x)=\frac{2}{\pi}\int_L^U\frac{x+u}{\sqrt{1-u^2}}\,du
       =\frac{2}{\pi}\left(\frac{\pi x}{2}-x\right)>0.
$$
Here $L^2+U^2=1$, $L<0<U$ and $L+U=-x$. For $x\ge1$ monotonicity is immediate. The constant case $B=0$ is trivial.

Take expectations. For any fixed $\theta$ the two Gaussians have correlation $\rho I$ with $\rho=1/\sqrt2$. The covariance of their quadratic values equals $\rho^2\operatorname{Var}Q$, by conditioning on one Gaussian. The covariance of the absolute values is nonnegative, since the pair has the same law as $\sqrt\rho Z+\sqrt{1-\rho}Z_i$, $i=1,2$, for independent standard $Z,Z_1,Z_2$, and conditioning on $Z$ gives a variance. Thus the expected squared difference for the absolute values is at most $2\operatorname{Var}|Q|$, while that for the original values is $\operatorname{Var} Q$. This proves (2).

Set $c=1/2+1/\pi$. Equation (2) gives
$(\mathbb E |Q|)^2\le \|P_0Q\|^2+c\|P_2Q\|^2$. Thus every $|\omega|\le1$ satisfies
$\|P_0\omega\|^2+c^{-1}\|P_2\omega\|^2\le1$ by testing with $Q=P_0\omega+c^{-1}P_2\omega$. Since $a<b$ and $c/a+(1-c)/b\le1$ (use $\pi>3.14$), we get
$$
 \|P_0\omega\|^2+a^{-1}\|P_2\omega\|^2+b^{-1}\|P_*\omega\|^2\le1.
$$
Use weighted Cauchy–Schwarz with $\omega=\operatorname{sign} F$ for (1).

## 2. The centered difference

Let $m\ge0$ be a real function of unit $L^2$ norm in phase, possibly with an additional time variable or other measure-space parameters. All norms and integrals over its arguments include these parameters. Define the velocity averages and differences by
$$
 Y=\tfrac12(\tau_{\sqrt t G}m+\tau_{-\sqrt t G}m),\qquad
 F=Y-m,\qquad t>0 ,
$$
with $\tau$ velocity translation. By partial Fourier transformation with velocity frequency $\eta$, let $U=|\eta|^2/2$ under the probability measure $|\widehat m|^2$ with Plancherel normalization. Assume $k>0$ and
$$
 \mathbb E U=k,\qquad H(t)=\mathbb E e^{-tU}\le(1+t)^{-k}\quad(t>-1).
$$
The negative interval ensures all moments are finite. Second differentiation at the point of contact $0$ gives $\mathbb E U^2\le k(1+k)$. In fact that second moment bound and the first moment and nonnegative-$t$ inequalities suffice.

Write $P(t)=\mathbb E_G\int m F_+$. Then
$$
 P(t)\le \frac12\left(
 t\sqrt{\frac{(273/100) k(1+k)}{1+(13/8)t(1+k)}}
 -1+(1+t)^{-k}\right).
 \tag{3}
$$

Indeed $\mathbb E_G\int m F=H(t)-1$, while by Cauchy–Schwarz and (1),
$$
 \left(\int m\,\mathbb E_G |F|\right)^2
 \le \int (\mathbb E_G |F|)^2
 \le \mathbb E B(tU),
$$
where
$$
 B(x)=(1-e^{-x})^2+2a x^2 e^{-2x}
       +\frac b2\left[(1-e^{-2x})^2-4x^2 e^{-2x}\right].
$$
For this last identity first apply (1) at each point of the arguments of $m$. After integrating, apply Plancherel to the projected terms, using that Fourier transformation and Gaussian projection commute on the product $L^2$ space. At frequency $\eta$ the multiplier is $\cos(\sqrt{2x}\,g)-1$ with $x=t|\eta|^2/2$ and $g$ a standard Gaussian in the direction of $\eta$. Its Gaussian mean is $e^{-x}-1$, its centered quadratic projection is $-x e^{-x}(g^2-1)$ by differentiating the Gaussian characteristic function, and its variance is $(1-e^{-2x})^2/2$. At zero frequency the multiplier vanishes.

We have for every $x\ge0$
$$
 B(x)\le \frac{273}{100}\frac{x^2}{1+13x/8}.
 \tag{4}
$$
Here is a rational verification. Write $a,b$ as in (1), $d=13/8$, $A=1+2a=273/100$. Let $u_n$ be the coefficient of $(4x)^n/n!$ in $e^{4x}B(x)$ for $n\ge1$,
$$
 u_n=1+b/2-2(3/4)^n
 +2^{-n}\left(1-b+\tfrac12(a-b)n(n-1)\right),
 \qquad u_0=0.
$$
For $(Ax^2-(1+dx)B(x))e^{4x}$ the corresponding coefficients vanish through index 2. The coefficients $A n(n-1)/16-u_n-d n u_{n-1}/4$ at $n=3,\ldots,9$ have lower bounds
$$
 (2,96,90,95,298,847,1826)/1000
$$
respectively, by substitution. For $n\ge10$ use $u_j\le 1+b/2$ to bound the coefficient below by $A n(n-1)/16-(1+b/2)(1+d n/4)>0$. This proves (4).

Under the size-biased probability $U/k$, the mean of $U$ is at most $1+k$. Concavity and monotonicity of $u/(1+dtu)$ yield
$$
 \mathbb E B(tU)\le A t^2 k\frac{1+k}{1+d t(1+k)}.
$$
Using $2F_+=|F|+F$ now gives (3).

## 3. Joint gain bound at larger scales

Put $h=(1+t)^{-k}$ and $v=(1+(1+4t)^{-k})/2$. A second bound valid for all $t>0$ is
$$
 P(t)\le \frac v4-\frac{(v/2-h)_+^2}{v}.
 \tag{5}
$$
Indeed $\mathbb E_G\int Y^2=(1+H(4t))/2\le v$, and on the set $Y>m$ put $z=\mathbb E_G\int mY 1_{Y>m}$. Positivity gives $0\le z\le H(t)\le h$. Cauchy–Schwarz gives $\mathbb E_G\int m^2 1_{Y>m}\ge z^2/v$. Thus $P(t)\le z-z^2/v$, whose maximum for $0\le z\le h$ is (5).
